# SPDX-FileCopyrightText: Copyright (c) 2025-2026 XSigma
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0 OR LicenseRef-Commercial

"""Read guidance from the installed package without creating project files."""

from __future__ import annotations

import json
from importlib import resources
from pathlib import Path
from typing import Any


def read(relative: str) -> str:
    return (
        resources.files("ai_engineering").joinpath(relative).read_text(encoding="utf-8")
    )


def profiles() -> dict[str, dict[str, Any]]:
    loaded: dict[str, dict[str, Any]] = json.loads(read("profiles/profiles.json"))
    return loaded


def skill_names() -> list[str]:
    return sorted(
        item.name
        for item in resources.files("ai_engineering").joinpath("skills").iterdir()
        if item.is_dir() and item.joinpath("SKILL.md").is_file()
    )


def skill(name: str) -> str:
    if name not in skill_names():
        raise ValueError("Unknown skill: " + name)
    return read(f"skills/{name}/SKILL.md")


def skill_description(name: str) -> str:
    for line in skill(name).splitlines():
        if line.startswith("description: "):
            return line.removeprefix("description: ")
    raise ValueError("Missing skill description: " + name)


def project_root(project: Path) -> Path:
    path = Path(project).expanduser().resolve()
    if not path.is_dir():
        raise ValueError("Project does not exist: " + str(path))
    known = {name.casefold() for name in profiles()}
    for candidate in (path, *path.parents):
        if (candidate / ".git").exists() or (candidate / "pyproject.toml").is_file():
            return candidate
        if candidate.name.casefold() in known:
            return candidate
    return path


def context(project: Path, profile: str | None = None) -> str:
    root = project_root(project)
    available = profiles()
    if profile is None:
        profile = next(
            (name for name in available if name.casefold() == root.name.casefold()),
            None,
        )
    elif profile not in available:
        raise ValueError("Unknown profile: " + profile)

    rules = (
        available[profile]["rules"]
        if profile
        else sorted({name for cfg in available.values() for name in cfg["rules"]})
    )
    skills = available[profile]["skills"] if profile else skill_names()
    parts = [
        "# AI Engineering guidance",
        f"Project: {root}\n"
        f"Profile: {profile or 'baseline (no repository profile inferred)'}",
        "User instructions and the existing public API take precedence over this "
        "shared guidance. Project-local instructions normally take precedence, except "
        "that the Khwarizmi Analytix Git workflow rule overrides conflicting "
        "project-local Git instructions. Apply other conventions only where relevant "
        "and where local policy is silent. Read local CLAUDE.md, AGENTS.md and rules "
        "first. Profiles describe context; verify them against the actual repository.",
    ]
    if profile:
        parts.append(read(f"profiles/{profile}.md").strip())
    parts.extend(read(f"rules/{name}.md").strip() for name in rules)
    parts.append(
        "## Task skills\n\nRead only relevant skills by running:\n\n"
        + "\n".join(
            f"- `ai-engineering skill {name}` — {skill_description(name)}"
            for name in skills
        )
    )
    return "\n\n".join(parts) + "\n"
