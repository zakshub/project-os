# Verification Scripts (`scripts/`)

> **Why this folder exists (in simple English):**  
> Manual proofreading misses broken links, YAML typos, or broken CI steps. These automated scripts verify the entire `zakshub/project-os` repository—and execute all 4 starter GitHub Actions workflows against real test fixtures—on every push and Pull Request.

## Contents

| File | Purpose |
| :--- | :--- |
| **[validate_repo.py](./validate_repo.py)** | Validates required paths, YAML syntax & workflow security (`permissions: contents: read`), `.agents/skills.json`, all 5 Antigravity `SKILL.md` frontmatter blocks, internal Markdown links, template sync between `templates/github/` and `.github/`, empty directories, and secret safety. |
| **[test_starter_workflows.py](./test_starter_workflows.py)** | Executes the exact shell commands from all 4 starter workflows (`python-ci.yml`, `node-ts-ci.yml`, `go-ci.yml`, `static-docs-ci.yml`) against temporary fixture projects to prove each workflow runs and passes. |

## How to Run Locally
```bash
python3 scripts/validate_repo.py
python3 scripts/test_starter_workflows.py --target all
```
