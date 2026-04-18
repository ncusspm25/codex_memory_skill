# Project Memory File Conventions

Use these conventions when reading or updating the Markdown memory files.

## Read Order

For a fresh session, read the files in this order:

1. `memory/project-memory.md`
2. `memory/next-steps.md`
3. newest 3 files in `memory/session-log/`
4. `memory/known-issues.md` when relevant

## `memory/project-memory.md`

Purpose: store stable project context that should survive many sessions.

Recommended sections:

- Project Snapshot
- Tech Stack
- Dev Commands
- Test Strategy
- Deploy Notes
- Architecture Decisions
- User Preferences
- Watchouts

Update this file when the repo's durable facts change. Do not use it for day-to-day task churn.

## `memory/next-steps.md`

Purpose: track the current priority queue.

Recommended sections:

- Highest Priority
- Next Up
- Later
- Blockers

Keep this file short. Remove stale items when they are done or no longer relevant.

## `memory/known-issues.md`

Purpose: capture recurring or high-value troubleshooting knowledge.

Each entry should include:

- Problem
- Trigger
- Fix or Workaround
- Status

Prefer actionable notes over long narrative histories.

## `memory/session-log/YYYY-MM-DD-HHMM-session-summary.md`

Purpose: record what happened in one work block.

Recommended sections:

- Date / Time
- Goal
- Completed
- Files Changed
- Still Open
- Suggested Next Step

Treat session summaries as append-only history. Fix errors if needed, but do not repurpose old entries into a rolling status page.

## Update Heuristics

- Stable fact: `project-memory.md`
- Current queue: `next-steps.md`
- Reusable pitfall: `known-issues.md`
- What happened this session: `session-log/...`

When in doubt, prefer a short session summary plus a small targeted update to one stable file.
