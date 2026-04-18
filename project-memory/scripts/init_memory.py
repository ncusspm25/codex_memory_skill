#!/usr/bin/env python3
"""Initialize or repair the standard Markdown memory layout for a project."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def copy_template(source: Path, destination: Path, force: bool) -> str:
    if destination.exists() and not force:
        return f"kept    {destination}"

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    return f"wrote   {destination}"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create the standard memory/ structure for a Codex project."
    )
    parser.add_argument(
        "--project-root",
        default=".",
        help="Target repository root. Defaults to the current working directory.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files with template content.",
    )
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    skill_root = Path(__file__).resolve().parent.parent
    templates_dir = skill_root / "assets" / "templates"
    memory_dir = project_root / "memory"
    session_log_dir = memory_dir / "session-log"

    memory_dir.mkdir(parents=True, exist_ok=True)
    session_log_dir.mkdir(parents=True, exist_ok=True)

    files = {
        templates_dir / "project-memory.md": memory_dir / "project-memory.md",
        templates_dir / "known-issues.md": memory_dir / "known-issues.md",
        templates_dir / "next-steps.md": memory_dir / "next-steps.md",
    }

    print(f"project_root: {project_root}")
    print(f"memory_root:  {memory_dir}")
    print(f"session_log:  {session_log_dir}")

    for source, destination in files.items():
        print(copy_template(source, destination, args.force))

    print(f"ready   {session_log_dir}")
    print(
        "note    Use assets/templates/session-summary.md as the structure for new "
        "session log entries."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
