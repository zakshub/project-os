# AGENTS.md — Antigravity Operating Rules for `zakshub/project-os`

This repository is the **canonical Project Operating System** for all `zakshub` repositories. Any AI agent or contributor modifying this repository must follow these rules.

## Purpose & Authority
- `zakshub/project-os` holds shared governance, lifecycle guides, procedures, standards, checklists, templates, and reusable Antigravity Skills.
- Other `zakshub` repositories link back here instead of duplicating full process manuals.

## Mandatory Reading Order Before Editing
1. Read [README.md](./README.md) and [START_HERE.md](./START_HERE.md).
2. Read [antigravity/OPERATING_INSTRUCTIONS.md](./antigravity/OPERATING_INSTRUCTIONS.md).
3. Inspect the target section's `README.md` before adding or changing any standard or template.

## Editing & Safety Rules
1. **Plain English first:** Every document, template, and report must remain understandable to a non-developer founder. Explain technical terms concisely.
2. **No empty directories:** Never commit empty placeholder directories or stub files without real content.
3. **Keep templates synced:** Any updates to GitHub Issue Forms or Pull Request templates in `templates/github/` must stay aligned with `.github/` in this repository (and vice versa) unless a documented exception applies.
4. **Never commit secrets:** No API keys, OAuth tokens, passwords, private keys, or personal data.
5. **Respect protected repos:** Never instruct agents to modify `zakshub/grow`, `zakshub/designer`, `zakshub/studio`, `zakshub/repo2skills`, or external collaborator repositories without explicit owner approval.
6. **Follow Git standards:** Use short-lived branches and Pull Requests for substantial changes to `project-os`. Never rewrite `main` history (`git push --force` is forbidden).

## Mandatory Verification Before Reporting Completion
Always run the repository validation script and confirm zero failures:

```bash
python3 scripts/validate_repo.py
```

Never claim changes are verified unless `scripts/validate_repo.py` passes cleanly after your final edit.
