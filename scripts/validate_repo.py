#!/usr/bin/env python3
"""
Automated integrity validator for zakshub/project-os.

Checks:
1. Required top-level files and directories exist.
2. No empty directories exist (ignoring .git).
3. All YAML files parse cleanly (requires PyYAML if installed, plus fallback check).
4. All Antigravity SKILL.md files contain valid YAML frontmatter with `name` and `description`.
5. All relative Markdown links resolve to real files or directories.
6. Templates in templates/github/ stay synchronized with .github/.
7. No obvious secret/token patterns appear in tracked files.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_PATHS = [
    "README.md",
    "START_HERE.md",
    "AGENTS.md",
    "docs/00-principles-and-glossary.md",
    "docs/RISK_REGISTER.md",
    "docs/decisions/ADR-0001-github-native-project-os.md",
    "lifecycle/README.md",
    "portfolio/classification-system.md",
    "portfolio/repository-inventory.md",
    "procedures/new-project-creation.md",
    "procedures/project-onboarding.md",
    "procedures/existing-project-assessment.md",
    "procedures/github-projects-guide.md",
    "procedures/deployment-and-rollback.md",
    "procedures/monitoring-and-maintenance.md",
    "procedures/release-management.md",
    "procedures/status-reporting.md",
    "procedures/project-completion-and-archival.md",
    "standards/issue-creation-standards.md",
    "standards/git-and-release-management.md",
    "standards/testing-and-qa.md",
    "standards/decision-records-and-risks.md",
    "checklists/security-and-privacy.md",
    "checklists/production-readiness.md",
    "tools/tool-integration-register.md",
    "antigravity/OPERATING_INSTRUCTIONS.md",
    "antigravity/AGENTS-template.md",
]

SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_required_paths(errors: list[str]) -> None:
    for rel in REQUIRED_PATHS:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required file: {rel}")


def check_no_empty_dirs(errors: list[str]) -> None:
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.is_dir():
            children = [c for c in path.iterdir() if c.name != "__pycache__"]
            if not children:
                errors.append(f"Empty directory found: {path.relative_to(ROOT)}")


def check_yaml_files(errors: list[str]) -> int:
    yaml_files = [
        p for p in ROOT.rglob("*")
        if ".git" not in p.parts and p.suffix in (".yml", ".yaml")
    ]
    try:
        import yaml  # type: ignore
    except ImportError:
        yaml = None

    for yf in yaml_files:
        text = yf.read_text(encoding="utf-8")
        if not text.strip():
            errors.append(f"Empty YAML file: {yf.relative_to(ROOT)}")
            continue
        if yaml is not None:
            try:
                parsed = yaml.safe_load(text)
                if parsed is None:
                    errors.append(f"YAML parsed as empty: {yf.relative_to(ROOT)}")
            except Exception as exc:
                errors.append(f"YAML parse error in {yf.relative_to(ROOT)}: {exc}")
    return len(yaml_files)


def check_skills(errors: list[str]) -> int:
    skill_files = sorted((ROOT / "antigravity" / "skills").glob("*/SKILL.md"))
    if not skill_files:
        errors.append("No Antigravity SKILL.md files found under antigravity/skills/")
        return 0

    try:
        import yaml  # type: ignore
    except ImportError:
        yaml = None

    for sf in skill_files:
        text = sf.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"Skill missing YAML frontmatter start: {sf.relative_to(ROOT)}")
            continue
        parts = text.split("\n---\n", 1)
        if len(parts) != 2:
            errors.append(f"Skill missing YAML frontmatter closing delimiter: {sf.relative_to(ROOT)}")
            continue
        fm_raw = parts[0][4:]
        if yaml is not None:
            try:
                fm = yaml.safe_load(fm_raw) or {}
            except Exception as exc:
                errors.append(f"Skill frontmatter YAML error in {sf.relative_to(ROOT)}: {exc}")
                continue
            name = fm.get("name", "")
            desc = fm.get("description", "")
            if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9-]+", name):
                errors.append(f"Invalid skill `name` in {sf.relative_to(ROOT)}: {name!r}")
            if not isinstance(desc, str) or len(desc.strip()) < 20:
                errors.append(f"Invalid/short skill `description` in {sf.relative_to(ROOT)}")
            if name != sf.parent.name:
                errors.append(
                    f"Skill folder `{sf.parent.name}` does not match frontmatter name `{name}`"
                )
        else:
            if "name:" not in fm_raw or "description:" not in fm_raw:
                errors.append(f"Skill frontmatter missing name/description: {sf.relative_to(ROOT)}")
    return len(skill_files)


def check_markdown_links(errors: list[str]) -> int:
    md_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
    checked = 0
    for md in md_files:
        # Strip fenced code blocks so example template links inside code blocks aren't checked
        text = md.read_text(encoding="utf-8")
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        # Skip placeholder example links inside templates/docs/
        is_template = "templates" in md.parts and "docs" in md.parts and md.name != "README.md"
        if is_template:
            continue
        for match in LINK_RE.finditer(text_no_code):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md.parent / target_path).resolve()
            checked += 1
            if not resolved.exists():
                errors.append(
                    f"Broken link in {md.relative_to(ROOT)}: `{target}` -> {resolved}"
                )
    return checked


def check_github_template_sync(errors: list[str]) -> int:
    tpl_root = ROOT / "templates" / "github"
    gh_root = ROOT / ".github"
    synced = 0
    for src in tpl_root.rglob("*"):
        if src.is_dir() or src.name == "README.md":
            continue
        rel = src.relative_to(tpl_root)
        dst = gh_root / rel
        if not dst.exists():
            errors.append(f"Missing dogfooded template in .github/: {rel}")
            continue
        if src.read_text(encoding="utf-8") != dst.read_text(encoding="utf-8"):
            errors.append(f"Template out of sync between templates/github/{rel} and .github/{rel}")
        synced += 1
    return synced


def check_secrets(errors: list[str]) -> None:
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or path.is_dir() or path.name == "validate_repo.py":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"Possible secret pattern matched in {path.relative_to(ROOT)}")


def main() -> int:
    errors: list[str] = []
    check_required_paths(errors)
    check_no_empty_dirs(errors)
    yaml_count = check_yaml_files(errors)
    skill_count = check_skills(errors)
    link_count = check_markdown_links(errors)
    sync_count = check_github_template_sync(errors)
    check_secrets(errors)

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"VALIDATION PASSED: {len(REQUIRED_PATHS)} required paths, "
        f"{yaml_count} YAML files, {skill_count} Antigravity skills, "
        f"{link_count} internal Markdown links, {sync_count} synced GitHub templates, "
        f"0 empty directories, 0 secret matches."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
