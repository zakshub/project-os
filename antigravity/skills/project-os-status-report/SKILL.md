---
name: project-os-status-report
description: >-
  Generate an honest, plain-English project or phase status report grounded in
  verified commits, pull requests, issues, test outputs, and GitHub Projects state.
  Use this skill at the end of a development phase, milestone, or weekly check-in.
---

# Project OS — Plain-English Status Reporting

Produce clear, verified status updates that a non-developer owner can read in two minutes.

## Steps
1. **Gather real evidence first (never guess):**
   - Check recent commits (`git log -n 10 --oneline`), open/merged PRs (`gh pr list`), open/closed issues (`gh issue list`), CI runs (`gh run list`), and releases (`gh release list`).
   - Check current **Zakshub Portfolio** state (`gh project item-list 2 --owner zakshub`) if updating portfolio status.
2. **Write the 7-part plain-English report:**
   1. **What was completed** (only verified work—with a 1-sentence simple-English explanation of why each item exists).
   2. **What was created or changed** (exact files, repos, issues, PRs, or board fields).
   3. **Links** to every created/updated repository, document, issue, PR, and board.
   4. **Verification results** (exact commands run, real pass/fail outputs, and anything not yet tested).
   5. **Blockers, unresolved issues, and risks** (stated honestly with proposed mitigations).
   6. **Remaining tasks & next phase.**
   7. **Decisions requiring Zak's approval** (clear, numbered choices—never repeat already-decided questions).
3. **Sync repository docs:** Update the repository's `docs/PROJECT_STATUS.md` (if maintained) so future sessions start from accurate ground truth.

## Verification
- Confirm every link, test count, and status claim matches actual observed command output from the current session.
