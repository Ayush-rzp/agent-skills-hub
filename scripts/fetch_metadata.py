"""Fetch metadata for every repo in repos.tsv using the GitHub CLI.

Writes data/repos.json with stars, license, description, default branch,
pinned commit SHA and the path + name of every SKILL.md in the repo.
Needs `gh` logged in. No cloning required.

Cheap on API quota, so the weekly GitHub Action fits in its token's limit:
- repo metadata comes from GraphQL, 40 repos per request
- a repo's file tree is fetched again only when its commit changed
- if a repo cannot be fetched, its last known entry is kept
"""
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "repos.tsv"
OUT = ROOT / "data" / "repos.json"
BATCH = 40

# Security scanners whose SKILL.md files are test fixtures (some deliberately
# malicious). Keep the repo, but never offer those files for install.
FIXTURE_REPOS = {"snyk/agent-scan", "cisco-ai-defense/skill-scanner", "nvidia/skillspector"}

FIELDS = """
  nameWithOwner name url description stargazerCount forkCount isArchived createdAt
  watchers { totalCount }
  licenseInfo { spdxId }
  defaultBranchRef { name target { oid } }
"""


def gh(*args, attempts=4):
    for i in range(attempts):
        r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, encoding="utf-8")
        if r.returncode == 0:
            return json.loads(r.stdout)
        err = r.stderr.strip() or r.stdout.strip()
        # GraphQL returns partial data plus errors for missing repos: keep the data
        if r.stdout.strip().startswith("{") and '"data"' in r.stdout:
            return json.loads(r.stdout)
        if "Not Found" in err or i == attempts - 1:
            raise RuntimeError(err)
        time.sleep(2 * (i + 1))


def read_manifest():
    rows = []
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        cat, repo = line.split("\t")
        rows.append((cat, repo))
    return rows


def graphql_meta(repos):
    """{requested owner/repo: repository fields or None}"""
    out = {}
    for start in range(0, len(repos), BATCH):
        chunk = repos[start : start + BATCH]
        parts = []
        for i, repo in enumerate(chunk):
            owner, name = repo.split("/")
            parts.append(f'r{i}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{{FIELDS}}}')
        data = gh("graphql", "-f", "query={" + "\n".join(parts) + "}").get("data") or {}
        for i, repo in enumerate(chunk):
            out[repo] = data.get(f"r{i}")
    return out


def skills_for(repo, sha, name):
    tree = gh(f"repos/{repo}/git/trees/{sha}?recursive=1")
    skills = []
    for item in tree.get("tree", []):
        p = item["path"]
        if item["type"] == "blob" and re.search(r"(^|/)SKILL\.md$", p, re.I):
            d = p.rsplit("/", 1)[0] if "/" in p else ""
            skills.append({"name": d.rsplit("/", 1)[-1] if d else name, "path": p})
    skills.sort(key=lambda s: s["path"].lower())
    if repo.lower() in FIXTURE_REPOS:
        skills = []
    return skills, tree.get("truncated", False)


def main():
    rows = read_manifest()
    cache = {}
    if OUT.exists():
        for x in json.loads(OUT.read_text(encoding="utf-8")):
            cache[x["repo"].lower()] = x
            cache[x.get("requested", x["repo"]).lower()] = x

    metas = graphql_meta([r for _, r in rows])
    results, errors, trees = [], [], 0

    def build(cat, repo):
        m = metas.get(repo)
        old = cache.get(repo.lower())
        if not m or not m.get("defaultBranchRef"):
            if old:
                return {**old, "category": cat, "requested": repo}, f"{repo}: not reachable, kept last known entry"
            return None, f"{repo}: not found"
        full = m["nameWithOwner"]
        sha = m["defaultBranchRef"]["target"]["oid"]
        if old and old.get("sha") == sha and old["repo"].lower() == full.lower():
            skills, truncated, fetched = old["skills"], old.get("tree_truncated", False), False
        else:
            try:
                skills, truncated = skills_for(full, sha, m["name"])
                fetched = True
            except Exception as e:  # noqa: BLE001
                if old:
                    return {**old, "category": cat, "requested": repo}, f"{repo}: tree failed ({e}), kept last known entry"
                return None, f"{repo}: {e}"
        if full.lower() in FIXTURE_REPOS:
            skills = []
        return {
            "requested": repo,
            "category": cat,
            "repo": full,
            "name": m["name"],
            "stars": m["stargazerCount"],
            "license": (m.get("licenseInfo") or {}).get("spdxId") or "NOASSERTION",
            "description": (m.get("description") or "").strip(),
            "branch": m["defaultBranchRef"]["name"],
            "sha": sha,
            "url": m["url"],
            "tree_truncated": truncated,
            "created": m["createdAt"][:10],
            "forks": m["forkCount"],
            "watchers": m["watchers"]["totalCount"],
            "archived": m["isArchived"],
            "skills": skills,
            "_fetched": fetched,
        }, None

    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        for res, err in ex.map(lambda cr: build(*cr), rows):
            if err:
                errors.append(err)
            if res:
                trees += res.pop("_fetched", False)
                results.append(res)

    # renamed repos redirect: keep the first entry per canonical name
    seen, unique = set(), []
    for x in results:
        if x["repo"].lower() not in seen:
            seen.add(x["repo"].lower())
            unique.append(x)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(unique, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"ok={len(unique)} trees_fetched={trees} warnings={len(errors)} "
          f"skills={sum(len(x['skills']) for x in unique)}")
    for e in errors:
        print("WARN", e, file=sys.stderr)


if __name__ == "__main__":
    main()
