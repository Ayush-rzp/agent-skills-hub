# Agent Skills Monorepo

One repository, **128 skill repositories** as git submodules, **19,236+ `SKILL.md` files**.
Researched and curated from GitHub by stars, usefulness and freshness: official packs, the big
frameworks, and a lot of small underrated skills that are easy to miss.

Each skill repo stays a real sub-repository: its own history, its own license, one command to update.
Nothing is copied or relicensed here.

Works with Claude Code, Codex, Cursor, Gemini CLI, Copilot and any agent that reads `SKILL.md`.

- [INDEX.md](INDEX.md): every individual skill with a direct link
- [data/repos.json](data/repos.json): machine-readable catalog (stars, license, pinned commit, skill paths)

## Quick start

```bash
# 1. Clone the hub only (fast: submodules are just pointers)
git clone https://github.com/Ayushhgit/agent-skills-hub.git skills && cd skills

# 2. Find a skill (works without downloading anything else)
python scripts/skills.py search tdd

# 3. Install it into ~/.claude/skills (downloads only that one sub-repo, shallow)
python scripts/skills.py install superpowers:test-driven-development

# Install into the current project instead (.claude/skills)
python scripts/skills.py install antialgorithm --project

# Install for another agent: --target ~/.codex/skills, ~/.cursor/skills, ...
```

Fetch whole sub-repos when you want to browse them:

```bash
python scripts/skills.py fetch 03-underrated          # one category
python scripts/skills.py fetch obra/superpowers       # one repo
git submodule update --init --depth 1                 # everything (large: several GB)
```

Update every pointer to the latest upstream commit and rebuild the catalog:

```bash
python scripts/fetch_metadata.py && python scripts/build.py
```

A weekly GitHub Action does this automatically (`.github/workflows/update.yml`).

> **Review before you install.** Skills are instructions plus scripts that your agent will follow and run.
> Read the `SKILL.md` and any bundled scripts first, the same as any code from the internet.
> `NVIDIA/SkillSpector` (in 08-security) can scan skills for malicious patterns.

## Catalog

Stars and skill counts as of the last metadata refresh.

### 01-official: Official

Skills published by the companies behind the tools (Anthropic, OpenAI, Google, Microsoft, Vercel, Cloudflare, Hugging Face, Sentry...).

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | 210.5k | 20 | NOASSERTION | Public repository for Agent Skills |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 59.5k | 7 | MIT | Teach your agent to use Obsidian and open formats including Markdown, Bases, JSON Canvas. |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 50.3k | 62 | Apache-2.0 | Official, Anthropic-managed directory of high quality Claude Code Plugins. |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42.3k | 497 | MIT | Community-contributed instructions, agents, skills, and configurations to help you make the most of GitHub Copilot. |
| [anthropics/financial-services](https://github.com/anthropics/financial-services) | 42.1k | 112 | Apache-2.0 | Anthropic skills and plugins for finance: research, modeling, analysis. |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | 38.5k | 256 | Apache-2.0 | Open source repository of plugins primarily intended for knowledge workers to use in Claude Cowork |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 36.2k | 9 | NOASSERTION | Vercel's official collection of agent skills |
| [openai/skills](https://github.com/openai/skills) | 30.6k | 44 | NOASSERTION | Skills Catalog for Codex |
| [google/skills](https://github.com/google/skills) | 26.5k | 250 | Apache-2.0 | Agent Skills for Google products and technologies |
| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 21.1k | 1 | MIT | Agent skills |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 18.6k | 16 | Apache-2.0 | A library of Agent Skills designed to work with the Stitch MCP server. Each skill follows the Agent Skills open standard, for compatibility… |
| [huggingface/skills](https://github.com/huggingface/skills) | 11.5k | 28 | Apache-2.0 | Give your agents the power of the Hugging Face ecosystem |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | 9.9k | 14 | NOASSERTION | Agent Skills |
| [dotnet/skills](https://github.com/dotnet/skills) | 6.6k | 98 | MIT | Repository for skills to assist AI coding agents with .NET and C# |
| [expo/skills](https://github.com/expo/skills) | 4.4k | 25 | MIT | A collection of AI agent skills for working with Expo projects and Expo Application Services |
| [cloudflare/skills](https://github.com/cloudflare/skills) | 3.7k | 25 | Apache-2.0 | Skills for teaching agents how to build on Cloudflare. |
| [microsoft/skills](https://github.com/microsoft/skills) | 3.4k | 216 | MIT | Skills, MCP servers, Custom Agents, Agents.md for SDKs to ground Coding Agents |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | 3.3k | 2 | MIT | Agent Skills to help developers using AI agents with Supabase |
| [anthropics/launch-your-agent](https://github.com/anthropics/launch-your-agent) | 1.8k | 2 | Apache-2.0 | Claude Code skills that take a founder from idea to a live Claude Managed Agent: interview, scope a v0, launch in their own account, grade… |
| [callstackincubator/agent-skills](https://github.com/callstackincubator/agent-skills) | 1.7k | 13 | MIT | A collection of agent-optimized React Native skills for AI coding assistants. |
| [langchain-ai/langchain-skills](https://github.com/langchain-ai/langchain-skills) | 1.4k | 31 | MIT |  |
| [getsentry/skills](https://github.com/getsentry/skills) | 1.3k | 32 | Apache-2.0 | Agent Skills used by the Sentry team for development. |
| [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) | 959 | 20 | MPL-2.0 | A collection of Agent skills and Claude Code plugins for HashiCorp products. |
| [posit-dev/skills](https://github.com/posit-dev/skills) | 602 | 31 | MIT | A collection of Claude Skills from Posit |

### 02-engineering: Engineering workflows

Methodologies and skill packs that change how an agent plans, codes, reviews, tests and ships.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 354.5k | 39 | MIT | Skills for Real Engineers. Straight from my .agents directory. |
| [obra/superpowers](https://github.com/obra/superpowers) | 341.7k | 15 | MIT | An agentic skills framework & software development methodology that works. |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 242.4k | 1 | NOASSERTION | A single CLAUDE.md/skill of Karpathy-style coding rules. |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 145.2k | 77 | MIT | Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and o… |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 126.0k | 26 | MIT | Production-grade engineering skills for AI coding agents. |
| [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | 64.0k | 0 | MIT | Command and workflow framework (no SKILL.md files). |
| [wshobson/agents](https://github.com/wshobson/agents) | 44.0k | 186 | MIT | Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, and Pi, written once i… |
| [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) | 36.1k | 3 | Apache-2.0 | Use Codex from Claude Code to review code or delegate tasks. |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 31.5k | 502 | MIT | 410 Claude Code skills & agent skills & plugins (120+ Agents, custom commands, 410+ skills, customizable references, scripts)for Claude Cod… |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | 28.7k | 19 | MIT | Planning with Files (PWF) is a Markdown planning skill for AI coding agents. Resume work after a context reset, keep parallel tasks separat… |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | 26.5k | 47 | MIT | Official Compound Engineering plugin for Claude Code, Codex, Cursor, and more |
| [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | 18.6k | 26 | MIT | A comprehensive collection of Agent Skills for context engineering, multi-agent architectures, and production agent systems. Use when build… |
| [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 12.8k | 71 | MIT | 71 Specialized Skills for Full-Stack Developers. Transform Claude Code into your expert pair programmer. |
| [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | 6.8k | 15 | MIT | n8n skillset for Claude Code to build flawless n8n workflows |
| [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) | 6.8k | 1 | MIT | SwiftUI agent skill for Claude Code, Codex, and other AI tools. |
| [Dimillian/Skills](https://github.com/Dimillian/Skills) | 4.1k | 16 | MIT | My Codex Skills |
| [ciembor/agent-rules-books](https://github.com/ciembor/agent-rules-books) | 3.5k | 14 | MIT | AGENTS.md rules / skills for AI coding agents: Codex, Cursor & Claude Code. Inspired by Clean Code, Refactoring, DDD, Clean Architecture an… |
| [Trystan-SA/product-engineer-skills](https://github.com/Trystan-SA/product-engineer-skills) | 2.1k | 15 | MIT | Agent skills for product engineers: count the clicks on your happy path, test flows against a UX budget, plan adoption, instrument analytic… |
| [NeoLabHQ/context-engineering-kit](https://github.com/NeoLabHQ/context-engineering-kit) | 1.9k | 204 | GPL-3.0 | Hand-crafted Claude Code Skills focused on improving agent results quality. Compatible with OpenCode, Cursor, Antigravity, Gemini CLI, and… |
| [michaelshimeles/rstack](https://github.com/michaelshimeles/rstack) | 1.6k | 7 | NOASSERTION | Agent skills and an AGENTS.md workflow template — isolate in worktrees, build to a service layer, prove with evidence, ship with before/aft… |
| [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills) | 1.6k | 131 | MIT | Professional Claude Code skills marketplace featuring production-ready skills for enhanced development workflows. |
| [skills-directory/skill-codex](https://github.com/skills-directory/skill-codex) | 1.5k | 1 | MIT | A claude code skill to delegate prompts to codex |
| [conorluddy/ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) | 1.4k | 1 | MIT | XCode CLI & Simulator Skill. Progressive disclosure of output. Minimises context & token use. Lets AI agents build, run sim & drive iOS app… |
| [dgreenheck/webgpu-claude-skill](https://github.com/dgreenheck/webgpu-claude-skill) | 1.3k | 1 | NOASSERTION | A Claude skill for developing WebGPU applications with Three.js |
| [Aaronontheweb/dotnet-skills](https://github.com/Aaronontheweb/dotnet-skills) | 1.3k | 40 | MIT | Claude Code skills and sub-agents for .NET Developers |
| [CharlesWiltgen/Axiom](https://github.com/CharlesWiltgen/Axiom) | 1.3k | 125 | MIT | Battle-tested Claude Code skills for modern xOS (iOS, iPadOS, watchOS, tvOS) development |
| [jezweb/claude-skills](https://github.com/jezweb/claude-skills) | 1.2k | 63 | MIT | Skills for Claude Code CLI such as full stack dev Cloudflare, React, Tailwind v4, and AI integrations. |
| [rshankras/claude-code-apple-skills](https://github.com/rshankras/claude-code-apple-skills) | 956 | 184 | MIT | Claude Code skills for Apple platform development (iOS, macOS, iPadOS) — product validation, code generation, App Store optimization, and m… |
| [mhattingpete/claude-skills-marketplace](https://github.com/mhattingpete/claude-skills-marketplace) | 706 | 18 | Apache-2.0 | Claude Code Skills for software engineering workflows - Git automation, testing, and code review |

### 03-underrated: Underrated and new

Small, sharp, newer skills that do one thing well. Several have under 3k stars and are easy to miss.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 128.0k | 28 | Apache-2.0 | why use many token when few token do trick. Skill + local proxy for coding agents: shorter answers, smaller tool output, every original rec… |
| [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | 40.7k | 2 | MIT | Turn books and documents into structured, on-demand Agent Skills — ready to study, reference, and apply knowledge across AI agents. |
| [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) | 17.3k | 1 | MIT | A Claude skill that writes the accurate prompts for any AI tool. Zero tokens or credits wasted. Full context and memory retention |
| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 14.5k | 1 | MIT | Agent skill: design any process, idea, or problem into an ICM workspace (folder structure as agent architecture), or restructure an existin… |
| [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) | 7.6k | 1 | MIT | ASD-STE100 Simplified Technical English rules, repurposed as a Claude Code skill for rewriting ambiguous agent-facing English. |
| [QingYunA/answer-me-with-html](https://github.com/QingYunA/answer-me-with-html) | 7.1k | 1 | MIT | Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。 |
| [Q00/ouroboros](https://github.com/Q00/ouroboros) | 6.5k | 27 | MIT | Interview-gated spec ("Seed") generation and self-improving agent loop. |
| [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) | 3.7k | 1 | NOASSERTION | LLM Council — a Claude Code skill that runs your decisions through 5 AI advisors with peer review |
| [Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) | 2.7k | 2 | MIT | Codex skill for removing defensive writing and strengthening prose. |
| [EricJujianZou/rederive](https://github.com/EricJujianZou/rederive) | 2.7k | 1 | MIT | Explain code that AI wrote for you, in an interview or at work. An open source Claude Code skill that asks how you would build each part of… |
| [DrCatHicks/learning-opportunities](https://github.com/DrCatHicks/learning-opportunities) | 2.6k | 2 | CC-BY-4.0 | A Claude or Codex skill for deliberate skill development during AI-assisted coding |
| [RobMitt/grill-me-skill](https://github.com/RobMitt/grill-me-skill) | 2.5k | 1 | NOASSERTION | Claude Code / Cowork skill: interview the user relentlessly until reaching shared understanding |
| [DreambigOu/ELI5](https://github.com/DreambigOu/ELI5) | 2.4k | 1 | MIT | ELI5 — A Claude Code skill that explains anything to anyone: kids, managers, engineers, parents. Adapts tone, vocabulary, and analogies to… |
| [mankidev/antialgorithm](https://github.com/mankidev/antialgorithm) | 2.1k | 1 | MIT | Anti-algorithm skill: steers the model off its first, most average pick. |
| [Jakeschincariol/arena-skill](https://github.com/Jakeschincariol/arena-skill) | 1.8k | 1 | MIT | When Claude keeps giving you bad answers, make 100 versions of it fight to the death. Same task, 100 different strategies, a bracket, one a… |
| [AhmadHassan-BTed/MyAgentIsSchizophrenic](https://github.com/AhmadHassan-BTed/MyAgentIsSchizophrenic) | 1.4k | 1 | MIT | Therapy for AI agents that forget your rules, invent functions and fake 'all tests pass'. A Claude Code skill built on how clinicians treat… |
| [mohi-devhub/antivibe](https://github.com/mohi-devhub/antivibe) | 1.1k | 1 | MIT | Learn what AI writes, not just accept it. A Claude Code skill that turns AI-generated code into educational deep dives. |
| [Kulaxyz/self-learning-skills](https://github.com/Kulaxyz/self-learning-skills) | 925 | 1 | MIT | A self-improving skill for AI coding agents (Claude Code, Cursor, AGENTS.md): recognize a hard-won golden path in a session and harvest it… |
| [karthikrshet/seed-skill](https://github.com/karthikrshet/seed-skill) | 8 | 13 | MIT | Seed skill: idea to funded startup (research, sizing, model, deck, SAFE math, YC review). |

### 04-design: Design and frontend

Taste, UI/UX, anti-slop interfaces and design systems.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 166.4k | 13 | MIT | An AI skill that provides design intelligence for building professional UI/UX across multiple platforms. |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 132.0k | 17 | MIT | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 129.2k | 26 | Apache-2.0 | The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, catch AI slop before it ships. |
| [heydamir/unslop](https://github.com/heydamir/unslop) | 32.5k | 1 | CC-BY-4.0 | A Claude skill that turns vibecoded, AI-looking UI into a designed interface |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | 14.4k | 17 | MIT | A collection of agent skills that help you build great interfaces. |
| [MengTo/Skills](https://github.com/MengTo/Skills) | 12.1k | 310 | MIT | Agent skills for designers and builders using Codex, Claude, Cursor, and other AI coding agents. At DesignCode, I teach courses on using AI… |
| [nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft) | 6.6k | 1 | MIT | An agent skill for building premium, immersive, scroll-driven websites. Works with Codex, Claude Code, and other coding agents. Also availa… |
| [bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills) | 4.1k | 67 | MIT | List of 67 awesome DESIGN.md and SKILL.md design skill files for agentic tools like Claude Design, Google Stitch, Codex, Cursor, and other… |
| [dominikmartn/nothing-design-skill](https://github.com/dominikmartn/nothing-design-skill) | 3.0k | 1 | MIT | A Claude Code skill for generating UI in the Nothing design language. Monochrome, typographic, industrial. |
| [abdiraimov-otabek/dashboard-design-skill](https://github.com/abdiraimov-otabek/dashboard-design-skill) | 1.6k | 1 | MIT | A Claude Code skill for clean, honest dashboard UI: KPI tiles, charts, date pickers, ranked lists, states, layouts and a screenshot QA pass… |
| [freshtechbro/claudedesignskills](https://github.com/freshtechbro/claudedesignskills) | 1.6k | 90 | MIT | A comprehensive collection of Claude Code skills for modern web development, specializing in 3D graphics, animation, and interactive web ex… |

### 05-browser-testing: Browser and testing

Let the agent drive a real browser, run Playwright and check its own work.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | 56.6k | 13 | Apache-2.0 | Browser automation CLI for AI agents |
| [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | 16.1k | 2 | Apache-2.0 | CLI for common Playwright actions. Record and generate Playwright code, inspect selectors and take screenshots. |
| [SawyerHood/dev-browser](https://github.com/SawyerHood/dev-browser) | 6.8k | 1 | MIT | A Claude Skill to give your agent the ability to use a web browser |
| [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) | 3.4k | 1 | MIT | General-purpose Playwright automation for coding agents |

### 06-docs-diagrams: Docs, diagrams and explainers

Architecture diagrams, draw.io, Excalidraw, HTML explainers and slide decks.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 113.0k | 6 | Apache-2.0 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and… |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 32.3k | 1 | MIT | An agent skill for creating detailed, interactive isometric illustrations of real-world machines and complex systems. Generates polished SV… |
| [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) | 31.6k | 1 | AGPL-3.0 | AI-agent Skill for generating polished HTML slide decks: editorial magazine and Swiss layouts, image prompts, social covers, and a WebGL/lo… |
| [nicobailon/visual-explainer](https://github.com/nicobailon/visual-explainer) | 11.9k | 1 | MIT | Agent skill that generates rich HTML pages or slide decks for diagrams, diff reviews, plan audits, data tables, and project recaps |
| [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill) | 11.4k | 1 | MIT | Agent skill that turns natural language, code, Terraform/K8s, Docker Compose, CI pipelines, SQL, OpenAPI, AsyncAPI, Protobuf and GraphQL in… |
| [zarazhangrui/codebase-to-course](https://github.com/zarazhangrui/codebase-to-course) | 5.9k | 1 | NOASSERTION | A Claude Code skill that turns any codebase into a beautiful, interactive single-page HTML course for non-technical vibe coders. |
| [axtonliu/axton-obsidian-visual-skills](https://github.com/axtonliu/axton-obsidian-visual-skills) | 3.7k | 3 | MIT | Visual Skills Pack for Obsidian: generate Canvas, Excalidraw, and Mermaid diagrams from text with Claude Code |
| [yctimlin/mcp_excalidraw](https://github.com/yctimlin/mcp_excalidraw) | 2.8k | 1 | MIT | MCP server and Claude Code skill for Excalidraw — programmatic canvas toolkit to create, edit, and export diagrams via AI agents with real-… |

### 07-research-writing: Research and writing

Science, social/web research, paper review and human-sounding prose.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 86.4k | 1 | MIT | The #1 agentic social search engine. AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sourc… |
| [blader/humanizer](https://github.com/blader/humanizer) | 83.2k | 2 | MIT | Agent skill that removes signs of AI-generated writing from text |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61.2k | 177 | MIT | Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,000+ scientists worldwide. 177 ready-to-use va… |
| [teng-lin/notebooklm-py](https://github.com/teng-lin/notebooklm-py) | 20.6k | 1 | MIT | Unofficial Python API and agentic skill for Google Gemini Notebook. Full programmatic access to Gemini Notebook's features—including capabi… |
| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 9.9k | 13 | MIT | AI agent skills for social media research. Outlier posts, comment mining, competitor teardowns, ad libraries & trends across TikTok, Instag… |
| [Oldcircle/geo-sleuth](https://github.com/Oldcircle/geo-sleuth) | 8.8k | 1 | MIT | An agent skill that finds where a photo was taken — OpenStreetMap geometry, elevation skylines, satellite imagery and street view — and sho… |
| [Spark-To-Paper-Skills/paperjury](https://github.com/Spark-To-Paper-Skills/paperjury) | 1.2k | 1 | MIT | Pre-submission AI review stress-test for research papers. A Claude Code skill: review, verdict, revise, verify. |

### 08-security: Security

Audits, vulnerability research, skill scanning and reverse engineering. For authorized work only.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 89.4k | 2 | MIT | A coding-agent skill for multi-phase security audits with independently verified, machine-readable findings |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 40.1k | 88 | MIT | A Claude Code skill bundle for bug hunting and external red-team work - 88 skills, 17 slash commands, 681 disclosed-report patterns curated… |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | 30.2k | 34 | Apache-2.0 | Security scanner for AI agent skills. Detect vulnerabilities, malicious patterns, security risks, prompt injection, data exfiltration, and… |
| [trailofbits/skills](https://github.com/trailofbits/skills) | 9.1k | 100 | CC-BY-SA-4.0 | Trail of Bits skills for security research, vulnerability detection, and audit workflows |
| [SimoneAvogadro/android-reverse-engineering-skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill) | 9.0k | 4 | Apache-2.0 | Claude Code skill to support Android app's reverse engineering |
| [gadievron/raptor](https://github.com/gadievron/raptor) | 4.1k | 13 | NOASSERTION | Raptor turns Claude Code into a general-purpose AI offensive/defensive security agent. By using Claude.md and creating rules, sub-agents, a… |

### 09-business: Marketing, product and business

Marketing, SEO, product management, founders and trading research.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 67.6k | 53 | MIT | Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering. |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 28.9k | 72 | MIT | PM Skills Marketplace: 100+ agentic skills, commands, and plugins — from discovery to strategy, execution, launch, and growth. |
| [Ryze-AI-Adgent/open-seo-mcp-claude-skills](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills) | 13.1k | 8 | MIT | Claude skills for SEO audits, keyword research, rank tracking, and AI referral analysis using the Ryze AI MCP connector. |
| [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11.2k | 199 | MIT | Claude Code skills for equity investors and traders — market analysis, technical charting, economic calendars, screeners, and trading strat… |
| [onvoyage-ai/gtm-engineer-skills](https://github.com/onvoyage-ai/gtm-engineer-skills) | 1.4k | 12 | MIT | Claude Code skill for improving website AEO (AI Engine Optimization) and GEO (Generative Engine Optimization) scores — 16 foundational chec… |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | 1.1k | 15 | MIT | Claude Code skills for startup founders — product briefs, competitor analysis, pricing strategy, pitch decks, and GTM plans from your termi… |

### 10-media-games: Media and games

Game dev, Blender, sprites, motion graphics and image/content pipelines.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 28.6k | 23 | MIT |  |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 17.0k | 83 | Apache-2.0 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game development skills for Godot, Unity, Unreal, Bevy, Phaser, three.js,… |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | 7.0k | 28 | MIT | Professional Blender 5.3 workflows as Agent Skills for Claude Code, Codex, Gemini CLI, Copilot and Cursor: modeling, UVs, PBR, baking, rigg… |
| [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) | 6.9k | 5 | MIT | Agent Skill for generating 2D sprite sheets and map, transparent PNG frames, and animated GIFs from prompts. |
| [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | 1.1k | 15 | MIT | 13 Claude Code skills for launch-grade motion graphics. Every frame is code. No After Effects, no video generator. |

### 11-mega-collections: Mega collections and directories

Huge aggregations and curated link lists. Big to clone: fetch only what you need.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 82.0k | 864 | NOASSERTION | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 60.5k | 0 | NOASSERTION | Curated link list of skills, hooks, commands and tools. |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 53.4k | 11281+ | MIT | 3,882+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection… |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | 44.5k | 5 | MIT | The `npx skills` installer CLI. |
| [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) | 38.4k | 0 | MIT | Curated link list (no SKILL.md files). |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | 35.2k | 934 | MIT | Open-source registry and CLI for Claude Code components: agents, commands, skills, hooks, MCPs, settings and mods |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | 28.3k | 0 | Apache-2.0 | The open Agent Skills specification. |
| [composio-community/awesome-codex-skills](https://github.com/composio-community/awesome-codex-skills) | 17.6k | 880 | NOASSERTION | A curated list of practical Codex skills for automating workflows across the Codex CLI and API. |
| [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) | 16.2k | 0 | NOASSERTION | Curated link list. |

## Licenses

Every submodule keeps its upstream license; check it before redistributing anything from it.
`NOASSERTION` means GitHub could not detect a standard license: treat it as all rights reserved
unless the repo says otherwise. The scripts and docs in this hub are MIT.
