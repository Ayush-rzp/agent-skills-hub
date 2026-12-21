"""Build the monorepo from data/repos.json.

- Writes .gitmodules (one submodule per repo, shallow, tracking its default branch)
- Registers each submodule at its pinned commit with `git update-index`
  (no cloning needed; the pointer is all git stores)
- Writes README.md (catalog) and INDEX.md (every individual SKILL.md)

Run after scripts/fetch_metadata.py.
"""
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "repos.json").read_text(encoding="utf-8"))

CATEGORIES = {
    "01-official": ("Official", "Skills published by the companies behind the tools (Anthropic, OpenAI, Google, Microsoft, Vercel, Cloudflare, Hugging Face, Sentry...)."),
    "02-engineering": ("Engineering workflows", "Methodologies and skill packs that change how an agent plans, codes, reviews, tests and ships."),
    "03-underrated": ("Underrated and new", "Small, sharp, newer skills that do one thing well. Several have under 3k stars and are easy to miss."),
    "04-design": ("Design and frontend", "Taste, UI/UX, anti-slop interfaces and design systems."),
    "05-browser-testing": ("Browser and testing", "Let the agent drive a real browser, run Playwright and check its own work."),
    "06-docs-diagrams": ("Docs, diagrams and explainers", "Architecture diagrams, draw.io, Excalidraw, HTML explainers and slide decks."),
    "07-research-writing": ("Research and writing", "Science, social/web research, paper review and human-sounding prose."),
    "08-security": ("Security", "Audits, vulnerability research, skill scanning and reverse engineering. For authorized work only."),
    "09-business": ("Marketing, product and business", "Marketing, SEO, product management, founders and trading research."),
    "10-media-games": ("Media and games", "Game dev, Blender, sprites, motion graphics and image/content pipelines."),
    "11-mega-collections": ("Mega collections and directories", "Huge aggregations and curated link lists. Big to clone: fetch only what you need."),
}

NOTES = {
    "anthropics/financial-services": "Anthropic skills and plugins for finance: research, modeling, analysis.",
    "gsd-build/get-shit-done": "Command and workflow framework (no SKILL.md files).",
    "VoltAgent/claude-code-skills": "Curated link list (no SKILL.md files).",
    "travisvn/awesome-claude-skills": "Curated link list.",
    "hesreallyhim/awesome-claude-code": "Curated link list of skills, hooks, commands and tools.",
    "agentskills/agentskills": "The open Agent Skills specification.",
    "vercel-labs/skills": "The `npx skills` installer CLI.",
    "multica-ai/andrej-karpathy-skills": "A single CLAUDE.md/skill of Karpathy-style coding rules.",
    "karthikrshet/seed-skill": "Seed skill: idea to funded startup (research, sizing, model, deck, SAFE math, YC review).",
    "mankidev/antialgorithm": "Anti-algorithm skill: steers the model off its first, most average pick.",
    "Q00/ouroboros": "Interview-gated spec (\"Seed\") generation and self-improving agent loop.",
}


def sh(*args):
    subprocess.run(args, cwd=ROOT, check=True)


def path_for(r):
    owner, name = r["repo"].split("/")
    return f"{r['category']}/{owner}__{name}"


def clean(text, limit=140):
    text = " ".join((text or "").split()).replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def stars(n):
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)


def count(r):
    n = len(r["skills"])
    return f"{n}+" if r["tree_truncated"] else str(n)


def write_gitmodules():
    lines = []
    for r in DATA:
        p = path_for(r)
        lines += [
            f'[submodule "{p}"]',
            f"\tpath = {p}",
            f"\turl = https://github.com/{r['repo']}.git",
            f"\tbranch = {r['branch']}",
            "\tshallow = true",
        ]
    (ROOT / ".gitmodules").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def register_gitlinks():
    current = subprocess.run(
        ["git", "ls-files", "-s"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout
    staged = {}
    for line in current.splitlines():
        meta, p = line.split("\t", 1)
        mode, sha, _ = meta.split()
        if mode == "160000":
            staged[p] = sha
    wanted = {path_for(r): r["sha"] for r in DATA}
    for p in staged.keys() - wanted.keys():
        sh("git", "rm", "--cached", "-q", p)
    for p, sha in wanted.items():
        (ROOT / p).mkdir(parents=True, exist_ok=True)
        if staged.get(p) != sha:
            sh("git", "update-index", "--add", "--cacheinfo", f"160000,{sha},{p}")


def write_readme():
    total = sum(len(r["skills"]) for r in DATA)
    out = [
        "# Agent Skills Monorepo",
        "",
        f"One repository, **{len(DATA)} skill repositories** as git submodules, **{total:,}+ `SKILL.md` files**.",
        "Researched and curated from GitHub by stars, usefulness and freshness: official packs, the big",
        "frameworks, and a lot of small underrated skills that are easy to miss.",
        "",
        "Each skill repo stays a real sub-repository: its own history, its own license, one command to update.",
        "Nothing is copied or relicensed here.",
        "",
        "Works with Claude Code, Codex, Cursor, Gemini CLI, Copilot and any agent that reads `SKILL.md`.",
        "",
        "- [INDEX.md](INDEX.md): every individual skill with a direct link",
        "- [data/repos.json](data/repos.json): machine-readable catalog (stars, license, pinned commit, skill paths)",
        "",
        "## Quick start",
        "",
        "```bash",
        "# 1. Clone the hub only (fast: submodules are just pointers)",
        "git clone https://github.com/Ayushhgit/agent-skills-hub.git skills && cd skills",
        "",
        "# 2. Find a skill (works without downloading anything else)",
        "python scripts/skills.py search tdd",
        "",
        "# 3. Install it into ~/.claude/skills (downloads only that one sub-repo, shallow)",
        "python scripts/skills.py install superpowers:test-driven-development",
        "",
        "# Install into the current project instead (.claude/skills)",
        "python scripts/skills.py install antialgorithm --project",
        "",
        "# Install for another agent: --target ~/.codex/skills, ~/.cursor/skills, ...",
        "```",
        "",
        "Fetch whole sub-repos when you want to browse them:",
        "",
        "```bash",
        "python scripts/skills.py fetch 03-underrated          # one category",
        "python scripts/skills.py fetch obra/superpowers       # one repo",
        "git submodule update --init --depth 1                 # everything (large: several GB)",
        "```",
        "",
        "Update every pointer to the latest upstream commit and rebuild the catalog:",
        "",
        "```bash",
        "python scripts/fetch_metadata.py && python scripts/build.py",
        "```",
        "",
        "A weekly GitHub Action does this automatically (`.github/workflows/update.yml`).",
        "",
        "> **Review before you install.** Skills are instructions plus scripts that your agent will follow and run.",
        "> Read the `SKILL.md` and any bundled scripts first, the same as any code from the internet.",
        "> `NVIDIA/SkillSpector` (in 08-security) can scan skills for malicious patterns.",
        "",
        "## Catalog",
        "",
        "Stars and skill counts as of the last metadata refresh.",
        "",
    ]
    for cat, (title, blurb) in CATEGORIES.items():
        rows = sorted([r for r in DATA if r["category"] == cat], key=lambda r: -r["stars"])
        if not rows:
            continue
        out += [f"### {cat}: {title}", "", blurb, "", "| Repo | Stars | Skills | License | What it is |", "|---|---:|---:|---|---|"]
        for r in rows:
            desc = clean(NOTES.get(r["repo"]) or r["description"])
            out.append(
                f"| [{r['repo']}]({r['url']}) | {stars(r['stars'])} | {count(r)} | {r['license']} | {desc} |"
            )
        out.append("")
    out += [
        "## Licenses",
        "",
        "Every submodule keeps its upstream license; check it before redistributing anything from it.",
        "`NOASSERTION` means GitHub could not detect a standard license: treat it as all rights reserved",
        "unless the repo says otherwise. The scripts and docs in this hub are MIT.",
        "",
    ]
    (ROOT / "README.md").write_text("\n".join(out), encoding="utf-8", newline="\n")


def write_index():
    out = [
        "# Skill Index",
        "",
        "Every `SKILL.md` found in the sub-repositories, linked at the pinned commit.",
        "Install any of them with `python scripts/skills.py install <repo-name>:<skill-name>`.",
        "",
        "Mega collections (11-mega-collections) are listed by repo only: they hold thousands of skills,",
        "many duplicated from the repos above. Browse them on GitHub or with `scripts/skills.py search`.",
        "",
    ]
    for cat, (title, _) in CATEGORIES.items():
        rows = [r for r in DATA if r["category"] == cat]
        if not rows:
            continue
        out += [f"## {cat}: {title}", ""]
        for r in rows:
            out.append(f"### [{r['repo']}]({r['url']}) ({count(r)} skills, {r['license']})")
            out.append("")
            if cat == "11-mega-collections":
                out.append(f"_{clean(NOTES.get(r['repo']) or r['description'], 200)}_")
            elif not r["skills"]:
                out.append("_No SKILL.md files: see the repo README._")
            else:
                for s in r["skills"]:
                    link = f"https://github.com/{r['repo']}/blob/{r['sha']}/{s['path']}"
                    folder = s["path"].rsplit("/", 1)[0] if "/" in s["path"] else "."
                    out.append(f"- [{s['name']}]({link}) `{folder}`")
            out.append("")
    (ROOT / "INDEX.md").write_text("\n".join(out), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write_gitmodules()
    register_gitlinks()
    write_readme()
    write_index()
    print(f"built {len(DATA)} submodules")
