#!/usr/bin/env python3
"""Validate every skill in skills/<discipline>/<skill>/SKILL.md.

Checks
- SKILL.md starts with a YAML frontmatter block (--- on line 1)
- `name`: 1-64 chars, lowercase a-z / 0-9 / single hyphens, equals the folder name
- `name` starts with a prefix allowed for its discipline (see PREFIXES)
- `name` is unique across the repository
- `description`: present, 1-1024 characters
- SKILL.md body is under 500 lines (warning)
- every discipline folder is listed in .claude-plugin/plugin.json "skills" and exists

Usage:  python scripts/validate_skills.py        (needs: pip install pyyaml)
Exit code 1 on errors, 0 otherwise.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PREFIXES = {
    "00-pipeline": ("pipeline-",),
    "screenwriting": ("script-",),
    "directing": ("direct-",),
    "cinematography": ("camera-",),
    "editing": ("edit-",),
    "color-grading": ("grade-",),
    "sound-and-voice": ("sound-", "voice-"),
    "ai-generation": ("gen-",),
    "titles-and-vfx": ("titles-", "vfx-"),
    "series-production": ("series-",),
}
MAX_LINES = 500

errors: list[str] = []
warnings: list[str] = []


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def read_frontmatter(path: Path) -> tuple[dict | None, int]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append(f"{rel(path)}: first line must be '---' (YAML frontmatter)")
        return None, len(lines)
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        errors.append(f"{rel(path)}: frontmatter is not closed with '---'")
        return None, len(lines)
    try:
        data = yaml.safe_load("\n".join(lines[1:end])) or {}
    except yaml.YAMLError as exc:
        errors.append(f"{rel(path)}: invalid YAML frontmatter: {exc}")
        return None, len(lines)
    if not isinstance(data, dict):
        errors.append(f"{rel(path)}: frontmatter must be a mapping")
        return None, len(lines)
    return data, len(lines)


def check_plugin_manifest(disciplines: list[Path]) -> None:
    try:
        manifest = json.loads(PLUGIN.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{rel(PLUGIN)}: cannot read: {exc}")
        return
    listed = manifest.get("skills", [])
    listed = [listed] if isinstance(listed, str) else listed
    normalised = {p.strip("./").rstrip("/") for p in listed}
    for entry in normalised:
        if not (ROOT / entry).is_dir():
            errors.append(f"{rel(PLUGIN)}: skills path does not exist: {entry}")
    for d in disciplines:
        if rel(d) not in normalised:
            errors.append(f"{rel(PLUGIN)}: discipline folder not registered in \"skills\": {rel(d)}")


def main() -> int:
    disciplines = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    check_plugin_manifest(disciplines)

    seen: dict[str, Path] = {}
    count = 0
    for discipline in disciplines:
        if discipline.name not in PREFIXES:
            warnings.append(f"{rel(discipline)}: unknown discipline (add its prefix to PREFIXES)")
        if (discipline / "SKILL.md").exists():
            errors.append(f"{rel(discipline)}/SKILL.md: skills must live one level deeper, in their own folder")
        for skill_dir in sorted(p for p in discipline.iterdir() if p.is_dir()):
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.exists():
                errors.append(f"{rel(skill_dir)}: missing SKILL.md")
                continue
            count += 1
            data, n_lines = read_frontmatter(skill_md)
            if data is None:
                continue
            name = data.get("name")
            desc = data.get("description")
            where = rel(skill_md)
            if not isinstance(name, str) or not name:
                errors.append(f"{where}: 'name' is required")
            else:
                if len(name) > 64 or not NAME_RE.match(name):
                    errors.append(f"{where}: invalid name '{name}' (a-z, 0-9, single hyphens, max 64)")
                if name != skill_dir.name:
                    errors.append(f"{where}: name '{name}' must equal folder name '{skill_dir.name}'")
                allowed = PREFIXES.get(discipline.name)
                if allowed and not name.startswith(allowed):
                    errors.append(f"{where}: name '{name}' must start with {' or '.join(allowed)}")
                if name in seen:
                    errors.append(f"{where}: duplicate name '{name}' (also {rel(seen[name])})")
                seen[name] = skill_md
            if not isinstance(desc, str) or not desc.strip():
                errors.append(f"{where}: 'description' is required")
            elif len(desc) > 1024:
                errors.append(f"{where}: description is {len(desc)} chars (max 1024)")
            if n_lines > MAX_LINES:
                warnings.append(f"{where}: {n_lines} lines (keep SKILL.md under {MAX_LINES}; move detail to references/)")

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error:   {e}")
    print(f"{count} skill(s) in {len(disciplines)} discipline(s): "
          f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
