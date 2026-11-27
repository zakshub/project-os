---
name: project-os-delivery
description: >-
  Execute any software development task, feature, user story, or bug fix inside a
  zakshub repository following the standardized 14-step Project OS delivery workflow
  (branching, planning, testing, documentation updates, pull requests, and verified reporting).
  Use this skill whenever asked to implement an issue, build a feature, or fix a bug.
---

# Project OS — 14-Step Delivery Workflow

Follow these steps in order for every development task in a `zakshub` repository.

## Pre-Flight Safety Check
1. Confirm the repository is **not** on the Protected list (`zakshub/grow`, `zakshub/designer`, `zakshub/studio`, `zakshub/repo2skills`, or external collaborator repos) unless Zak gave explicit approval.
2. Run `git status -sb` to verify working tree state and preserve any existing local uncommitted or unpushed user changes.

## Execution Steps
1. **Read `AGENTS.md`** (and `GEMINI.md` / `SENTINEL.md` if present) at the repository root.
2. **Read project documentation:** `README.md`, `docs/PRODUCT_BRIEF.md` or `PRD.md`, `docs/ARCHITECTURE.md`, `docs/DEVELOPMENT.md`, and `docs/PROJECT_STATUS.md`.
3. **Locate the GitHub Issue:** Inspect it with `gh issue view <number>`. If no issue exists for non-trivial work, propose creating one with clear Acceptance Criteria first.
4. **Review Acceptance Criteria:** Confirm every acceptance condition is unambiguous before editing files.
5. **Inspect existing code and tests:** Read the target modules and existing tests before writing new code.
6. **Draft a short plain-English plan** for substantial changes (files to touch, approach, risks, verification commands).
7. **Create a short-lived branch from `main`:** Use `feat/<num>-...`, `fix/<num>-...`, `docs/<num>-...`, or `chore/<num>-...`. Never create long-lived `MVP`/`V1` branches or rewrite history.
8. **Implement cleanly:** Match existing architecture; consult `/root/.intelligence/designer` for UI changes and `/root/.intelligence/studio` for imagery/artwork under the Designer–Studio Contract.
9. **Run all relevant tests, linters, and builds** after your changes.
10. **Fix every discovered failure** and re-run verification after your final edit.
11. **Update documentation** (`README.md`, `docs/DEVELOPMENT.md`, `docs/PROJECT_STATUS.md`, or ADRs as needed).
12. **Prepare a Pull Request** linked to the issue (`Closes #<number>`) using `.github/PULL_REQUEST_TEMPLATE.md` (requesting push/PR approval when required).
13. **Report actual verification results:** Exact commands run, real pass/fail counts, manual checks, and any gaps not tested.
14. **Verify before claiming done:** Never claim success without observed verification output.
