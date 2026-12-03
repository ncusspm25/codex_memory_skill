<p align="center">
  <img src="assets/hero.png" alt="Project Memory - Plain Markdown memory and session handoff skill for Codex" width="100%" />
</p>

<p align="center">
  <strong>Language:</strong>
  <a href="README.md">English</a> |
  <a href="docs/zh-TW/README.md">繁體中文</a>
</p>

<p align="center">
  <a href="project-memory/SKILL.md"><img src="https://img.shields.io/badge/skill-project--memory-E07856?style=flat" alt="Skill project-memory" /></a>
  <img src="https://img.shields.io/badge/dependencies-zero%20(stdlib)-2ea44f" alt="Zero dependencies" />
  <img src="https://img.shields.io/badge/storage-plain%20Markdown-181717" alt="Plain Markdown storage" />
  <a href="CODEX_MEMORY_SKILL_SPEC.md"><img src="https://img.shields.io/badge/spec-zh--TW-blue" alt="Specification in Traditional Chinese" /></a>
</p>

<p align="center">
  <a href="https://github.com/ncusspm25/codex_memory_skill"><img src="https://img.shields.io/github/stars/ncusspm25/codex_memory_skill?style=flat" alt="GitHub stars" /></a>
  <a href="https://github.com/ncusspm25/codex_memory_skill/forks"><img src="https://img.shields.io/github/forks/ncusspm25/codex_memory_skill?style=flat" alt="GitHub forks" /></a>
  <a href="https://github.com/ncusspm25/codex_memory_skill/issues"><img src="https://img.shields.io/github/issues/ncusspm25/codex_memory_skill?style=flat" alt="GitHub issues" /></a>
  <a href="https://github.com/ncusspm25/codex_memory_skill/commits/main"><img src="https://img.shields.io/github/last-commit/ncusspm25/codex_memory_skill?style=flat" alt="Last commit" /></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/-Python%203-3776AB?logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/-Markdown-000000?logo=markdown&logoColor=white" alt="Markdown" />
  <img src="https://img.shields.io/badge/-Codex-10A37F" alt="Codex" />
  <img src="https://img.shields.io/badge/-Claude%20Code-D97757" alt="Claude Code" />
  <img src="https://img.shields.io/badge/-Antigravity-4285F4" alt="Antigravity" />
</p>

> [!WARNING]
> **Official source & data-only boundary.** Install `project-memory` only from [github.com/ncusspm25/codex_memory_skill](https://github.com/ncusspm25/codex_memory_skill). Store only concise project context under `memory/`; never commit API keys, bearer tokens, `.env` secrets, or raw chat transcripts into Markdown memory files.

## Quick Links

<div align="center">

<table aria-label="Project Memory primary links">
<tr>
<td width="33%" align="center">
  <a href="#install-project-memory">
    <img src="assets/icons/install.svg" height="42" alt="Install Project Memory" /><br />
    <strong>Install &amp; Init</strong>
  </a><br />
  <sub>Pure stdlib · 1-command init</sub>
</td>
<td width="33%" align="center">
  <a href="project-memory/references/file-conventions.md">
    <img src="assets/icons/architecture.svg" height="42" alt="File Conventions" /><br />
    <strong>File Conventions</strong>
  </a><br />
  <sub>4-file layout · Read order 1→4</sub>
</td>
<td width="33%" align="center">
  <a href="docs/zh-TW/README.md">
    <img src="assets/icons/docs.svg" height="42" alt="Traditional Chinese Docs" /><br />
    <strong>繁體中文說明</strong>
  </a><br />
  <sub>安裝步驟 · 記憶結構 · MVP 規格</sub>
</td>
</tr>
</table>

</div>

<sub>**Lightweight, local-first, zero external services.** Human-editable Markdown files under `memory/` plus an idempotent Python 3 initializer script.</sub>

<p align="center"><a href="#install-project-memory">Jump to install ↓</a></p>

# Project Memory (`codex_memory_skill`)

Keep durable project context, active priorities, recurring pitfalls, and session handoffs in plain Markdown under `memory/` so future Codex sessions recover state immediately without external databases or background daemons.

```text
session start (read 1->4) -> work -> session end (write session-log + update changed files)
```

Instead of rebuilding project history from scratch on every fresh session, maintain four predictable Markdown files that humans can read and edit directly.

> Plain Markdown you can open in any editor — zero external APIs, zero vector databases.

| Included | Path | What it gives you |
| --- | --- | --- |
| Skill instructions | `project-memory/SKILL.md` | 4 core workflows: recall, initialize/repair, session summary, and decision logging |
| Initializer script | `project-memory/scripts/init_memory.py` | Non-destructive `memory/` scaffolding (`--force` to reset templates) using Python stdlib |
| Templates | `project-memory/assets/templates/` | 4 starter Markdown templates (`project-memory`, `next-steps`, `known-issues`, `session-summary`) |
| Conventions guide | `project-memory/references/file-conventions.md` | Read order, section schemas, and update heuristics |
| Starter layout | `memory/` | Example `memory/` folder demonstrating the exact directory structure |
| Design spec | `CODEX_MEMORY_SKILL_SPEC.md` | Original Traditional Chinese MVP specification and explicit non-goals |

## Install Project Memory

> [!IMPORTANT]
> Requires **Python 3** (standard library only) and an Agent Skills-compatible client such as Codex, Claude Code, or Antigravity.

### Recommended: install the `project-memory` skill folder

Clone the repository and copy `project-memory/` into your skills directory:

**macOS / Linux:**

```sh
git clone https://github.com/ncusspm25/codex_memory_skill.git /tmp/codex_memory_skill
mkdir -p "$HOME/.agents/skills"
cp -R /tmp/codex_memory_skill/project-memory "$HOME/.agents/skills/project-memory"
```

**Windows PowerShell:**

```powershell
git clone https://github.com/ncusspm25/codex_memory_skill.git "$env:TEMP\codex_memory_skill"
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force "$env:TEMP\codex_memory_skill\project-memory" "$HOME\.agents\skills\project-memory"
```

For Codex-specific or single-repo discovery, place `project-memory/` at `~/.codex/skills/project-memory/` or `.agents/skills/project-memory/` inside a repository.

### Initialize `memory/` in a target repository

Run from the installed skill directory (existing files are kept intact unless `--force` is passed):

```sh
python scripts/init_memory.py --project-root /path/to/your-repo
```

<details>
<summary><strong>Options &amp; non-destructive behavior of init_memory.py</strong></summary>

- `--project-root <path>`: Target repository root (defaults to `.`).
- `--force`: Overwrite existing `project-memory.md`, `known-issues.md`, and `next-steps.md` with template defaults. Without `--force`, existing files print `kept ...` and remain untouched.
- Always ensures `memory/session-log/` exists and preserves existing session logs.

</details>

## Start Using Project Memory

Invoke `$project-memory` in Codex or ask naturally:

```text
Use $project-memory to recover this repo's context, update memory files, and write a concise session handoff.
```

### Standard Read Order & Memory Layout

```text
memory/
|-- project-memory.md                         # 1. Stable snapshot, stack, commands, decisions
|-- next-steps.md                             # 2. Highest priority, next up, later, blockers
|-- session-log/
|   |-- YYYY-MM-DD-HHMM-session-summary.md    # 3. Read newest 3 summaries on session start
|-- known-issues.md                           # 4. Read on demand for recurring pitfalls & fixes
```

### Core Workflows

<details>
<summary><strong>1. Recover project context · 2. Initialize/repair · 3. End-of-session · 4. Important decisions</strong></summary>

1. **Recover Project Context:** Reads `project-memory.md`, `next-steps.md`, the newest 3 files in `session-log/`, and `known-issues.md` when troubleshooting; returns purpose, latest completed work, blockers, and immediate next actions.
2. **Initialize or Repair:** Runs `python scripts/init_memory.py --project-root <repo-root>` to scaffold missing files without touching existing user content.
3. **Write End-Of-Session Memory:** Appends one `YYYY-MM-DD-HHMM-session-summary.md` under `memory/session-log/` and refreshes `next-steps.md` (plus `known-issues.md` / `project-memory.md` only when actually changed).
4. **Record Important Decisions:** Captures durable tech-stack, data-flow, deployment, or permission decisions in `project-memory.md` instead of burying them in transient logs.

</details>

## Intentional Non-Goals (MVP Scope)

Per [CODEX_MEMORY_SKILL_SPEC.md](CODEX_MEMORY_SKILL_SPEC.md), this skill deliberately avoids:
- Background resident daemons
- Automatic transcript scraping
- Vector databases or embedding search
- Automatic multi-conversation compaction
- Modifying core Codex runtime behavior

## What's Inside

```text
codex_memory_skill/
|-- assets/
|   |-- hero.png
|   |-- icons/
|-- project-memory/
|   |-- SKILL.md
|   |-- agents/openai.yaml
|   |-- scripts/init_memory.py
|   |-- references/file-conventions.md
|   |-- assets/templates/
|       |-- project-memory.md
|       |-- next-steps.md
|       |-- known-issues.md
|       |-- session-summary.md
|-- memory/                                   # Starter layout example
|-- docs/zh-TW/README.md                      # Traditional Chinese README
|-- CODEX_MEMORY_SKILL_SPEC.md                # Original MVP design spec (zh-TW)
```

> Looking for cross-repo global archiving, `SessionStart` JSON hooks, and daily SHA-256 deduplication? See the companion skill [bonobo-mem](https://github.com/ncusspm25/bonobo-mem).
