# Procedure: Project Status Reporting

> **Plain-English summary:** A good status report takes 2 minutes to read and tells the honest truth—what is actually verified complete, what is in progress, what is blocked, and what decision Zak needs to make next.

---

## Reporting Rules
1. **Never exaggerate progress:** Only mark something "Completed" if it was built **and verified** with real tests or checks.
2. **Use plain English:** Explain every technical milestone or created item in one clear sentence anyone can understand.
3. **Surface blockers early:** If a permission, API quota, cost question, or design choice is blocking progress, highlight it at the top—not buried at the bottom.
4. **Keep reports concise:** One screen per active project or phase update.

---

## Standard Status Report Structure

Use [templates/docs/PROJECT_STATUS.md](../templates/docs/PROJECT_STATUS.md) inside each active repository, and report after every phase or weekly checkpoint using these 7 sections:

1. **Overall Health & Current Stage:** (`Green` / `Yellow` / `Red`, Lifecycle Stage `01–13`, Active Release target)
2. **What Was Completed (Verified):** Bullet list of finished work with links to PRs, commits, issues, or releases—and a 1-sentence plain-English explanation of each item.
3. **Verification Results:** Exact tests, CI checks, builds, or manual checks run and their real pass/fail outcomes.
4. **In Progress / Next Steps:** The next 1–3 concrete tasks lined up.
5. **Blockers, Bugs & Risks:** Unresolved problems, missing permissions, quota limits, or risks (with proposed mitigations).
6. **Decisions / Approvals Needed from Zak:** Numbered, clear questions requiring a yes/no or choice.
7. **Portfolio Sync:** Confirm **Zakshub Portfolio** statuses and dates match this report.
