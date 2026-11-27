---
name: project-os-repo-audit
description: >-
  Perform a safe, read-only audit and classification of an existing GitHub repository
  (purpose, status, docs, tech stack, branches, open issues/PRs, CI, releases, and
  local unpushed commits) before making any changes or onboarding it to Project OS.
  Use this skill whenever inspecting an unfamiliar, paused, or un-onboarded repository.
---

# Project OS — Read-Only Repository Audit

Never edit an existing repository until this read-only inspection is complete.

## Steps
1. **Check ownership and protection rules:**
   - Verify owner is `zakshub` (never modify external collaborator repositories).
   - Check if the repo is Protected (`grow`, `designer`, `studio`, `repo2skills`). If protected, stop and require explicit owner approval before proposing any modification.
2. **Check local Git safety (if cloned locally):**
   - Run `git status -sb` and `git log --branches --not --remotes --oneline`.
   - Record any uncommitted files or unpushed commits—never overwrite or discard them.
3. **Inspect GitHub metadata (read-only):**
   - Check default branch, branch count, visibility, archive flag, and recent commits (`gh repo view`, `gh api`).
   - Check open issues (`gh issue list`), open PRs (`gh pr list`), and releases (`gh release list`).
   - Inspect root files, `docs/`, existing agent rules (`AGENTS.md`, `GEMINI.md`, `SENTINEL.md`), and `.github/` (`workflows/`, `ISSUE_TEMPLATE/`, `PULL_REQUEST_TEMPLATE.md`).
4. **Classify honestly** using `portfolio/classification-system.md`:
   - `Active Substantial Product`, `Active Early / Client / Creative`, `Canonical Intelligence / Reference`, `Paused`, `Experimental / Prototype`, `Educational / Practice`, `Empty Reserved Namespace`, or `Archived`.
   - Never promote a `Paused` repository to `Active` automatically.
5. **Identify real gaps vs. unnecessary noise:**
   - List only missing Project OS items that genuinely add value for this repository's tier (`Small` / `Medium` / `Large`).
   - Explicitly note existing documentation, workflows, or conventions that must be preserved.

## Verification
- Confirm zero files, branches, issues, or boards were modified during the audit.
- Present findings in simple English and request approval before onboarding or editing.
