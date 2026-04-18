---
name: project-memory
description: Maintain a Markdown-based project memory system across Codex sessions. Use when Codex needs to recover repository context, answer what happened last time, prepare a handoff summary, initialize or repair a `memory/` folder, record important decisions, update long-term notes, write a session summary, or refresh `memory/project-memory.md`, `memory/next-steps.md`, `memory/known-issues.md`, and `memory/session-log/`.
---

# Project Memory

Keep durable project context in plain Markdown under `memory/` so future Codex sessions can recover state quickly without external services.

## Quick Start

1. If the repo does not have `memory/`, initialize it by running `python scripts/init_memory.py --project-root <repo-root>` from this skill directory.
2. When a user asks for recall or handoff, read memory files in this order:
   - `memory/project-memory.md`
   - `memory/next-steps.md`
   - the newest 3 files in `memory/session-log/`
   - `memory/known-issues.md` if the task is blocked, risky, or troubleshooting-heavy
3. When a task is ending, write one new session summary and update the stable memory files only if the work changed them.

## Operating Rules

- Prefer Markdown files that a human can open and edit directly.
- Preserve existing user content. Extend or refine it instead of rewriting everything.
- Keep stable facts in `project-memory.md`; keep short-lived priorities in `next-steps.md`.
- Add `known-issues.md` entries only for recurring or important pitfalls, not one-off noise.
- Write exactly one session summary per completed work block unless the user asks otherwise.
- Use filenames in `memory/session-log/` with `YYYY-MM-DD-HHMM-session-summary.md`.
- Do not invent commands, decisions, or status. Mark unknowns explicitly.
- Keep recall summaries concise. Link conclusions back to the memory files you read.

## Workflow

### Recover Project Context

Use this flow when the user asks for a recap, handoff, status check, or what happened last time.

1. Read `memory/project-memory.md` for stable context.
2. Read `memory/next-steps.md` for priorities and blockers.
3. Read the newest 3 session summaries for recent execution history.
4. Read `memory/known-issues.md` only if it seems relevant to the current task.
5. Produce a compact summary with:
   - project purpose and current direction
   - latest completed work
   - open work and blockers
   - immediate next actions

### Initialize Or Repair Memory Files

Use `scripts/init_memory.py` when the repo is missing the standard layout or needs the default files restored.

- By default, the script creates missing files and leaves existing files untouched.
- Use `--force` only when the user explicitly wants template content rewritten.
- Templates live under `assets/templates/`.

### Write End-Of-Session Memory

Use this flow near the end of a task or when the user asks for a summary/handoff.

1. Review the work done in the current task.
2. Create one new file in `memory/session-log/` using the session summary template.
3. Update `memory/next-steps.md` so it reflects the current top priorities.
4. Update `memory/known-issues.md` if you discovered a reusable pitfall or fix.
5. Update `memory/project-memory.md` only if a stable decision or workflow changed.

### Record Important Decisions

When architecture, tooling, deployment, permissions, or workflow conventions change, update `memory/project-memory.md` instead of burying the decision in a session summary.

Good candidates:

- technology choices
- data flow or module boundaries
- test or deploy commands
- coding conventions the user cares about
- long-lived constraints and assumptions

## File Guidance

Read `references/file-conventions.md` when you need the detailed expectations for each memory file.

Use the templates in `assets/templates/` as the default structure:

- `project-memory.md`
- `next-steps.md`
- `known-issues.md`
- `session-summary.md`

## Output Style

- Keep memory files scannable with short sections and bullets.
- Favor updates that are easy for future Codex sessions to parse quickly.
- Avoid duplicate information across multiple memory files.
- If the repo already has a stronger structure, adapt to it instead of forcing the template verbatim.
