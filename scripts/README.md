# Verification Scripts (`scripts/`)

> **Why this folder exists (in simple English):**  
> Manual proofreading misses broken links, typos in YAML templates, or accidental empty folders. This automated script checks the entire `zakshub/project-os` repository in seconds—both locally and automatically on GitHub Actions.

## Contents

| File | Purpose |
| :--- | :--- |
| **[validate_repo.py](./validate_repo.py)** | Validates all YAML files, Antigravity `SKILL.md` frontmatter, internal Markdown links, template sync between `templates/github/` and `.github/`, empty directories, and accidental secret patterns. |

## How to Run Locally
```bash
python3 scripts/validate_repo.py
```
