"""Fetch metadata for every repo in repos.tsv using the GitHub CLI.

Writes data/repos.json with stars, license, description, default branch,
pinned commit SHA and the path + name of every SKILL.md in the repo.
Needs `gh` logged in. No cloning required.
"""
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "repos.tsv"
OUT = ROOT / "data" / "repos.json"


def gh(*args):
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or r.stdout.strip())
    return json.loads(r.stdout)


def read_manifest():
    rows = []
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        cat, repo = line.split("\t")
        rows.append((cat, repo))
    return rows


def fetch(cat, repo):
    meta = gh(f"repos/{repo}")
    branch = meta["default_branch"]
    sha = gh(f"repos/{repo}/commits/{branch}")["sha"]
    tree = gh(f"repos/{repo}/git/trees/{sha}?recursive=1")
    skills = []
    for item in tree.get("tree", []):
        p = item["path"]
        if item["type"] == "blob" and re.search(r"(^|/)SKILL\.md$", p, re.I):
            d = p.rsplit("/", 1)[0] if "/" in p else ""
            name = d.rsplit("/", 1)[-1] if d else meta["name"]
            skills.append({"name": name, "path": p})
    skills.sort(key=lambda s: s["path"].lower())
    return {
        "category": cat,
        "repo": meta["full_name"],
        "name": meta["name"],
        "stars": meta["stargazers_count"],
        "license": (meta.get("license") or {}).get("spdx_id") or "NOASSERTION",
        "description": (meta.get("description") or "").strip(),
        "branch": branch,
        "sha": sha,
        "url": meta["html_url"],
        "tree_truncated": tree.get("truncated", False),
        "skills": skills,
    }


def main():
    rows = read_manifest()
    results, errors = [], []
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(fetch, c, r): (c, r) for c, r in rows}
        for f in cf.as_completed(futs):
            c, r = futs[f]
            try:
                results.append(f.result())
            except Exception as e:  # noqa: BLE001
                errors.append(f"{r}: {e}")
    order = {r: i for i, (_, r) in enumerate(rows)}
    results.sort(key=lambda x: order.get(x["repo"], 10**6))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"ok={len(results)} errors={len(errors)} skills={sum(len(x['skills']) for x in results)}")
    for e in errors:
        print("ERR", e, file=sys.stderr)


if __name__ == "__main__":
    main()
