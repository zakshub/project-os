# Procedure: Project Completion, Pause & Archival

> **Plain-English summary:** Finishing, pausing, or retiring a project cleanly is just as important as starting one. Good closure preserves your hard work and lessons learned while keeping your active workspace uncluttered.

> **Hard Safety Rule:**  
> **Never delete a repository, branch, issue, or GitHub Project board without Zak's explicit approval.** Prefer **Pausing** or **GitHub Archiving** (read-only preservation) over deletion.

---

## Option A: Pausing an Active Project (May Resume Later)

1. Commit and push any valuable local work on a clearly named branch (or record any unpushed local state honestly in `PROJECT_STATUS.md`).
2. Update `PROJECT_STATUS.md` with:
   - Status: **Paused** (with date and plain-English reason).
   - Last verified working commit/test result.
   - Exact "How to Resume" next step.
3. Update the item in **Zakshub Portfolio** (Status = `Backlog` or closed/archived from active sprint view) and update [portfolio/repository-inventory.md](../portfolio/repository-inventory.md) to `Paused`.
4. Pause or shut down any paid cloud hosting/APIs so the paused project costs \$0 while idle.

---

## Option B: Completing & Archiving a Project (No Further Development Planned)

1. **Verify final state:** Confirm final code is merged into `main`, final documentation is accurate, and a final GitHub Release tag (if applicable) is published.
2. **Write a short Closure Note** at the top of `README.md` (and `PROJECT_STATUS.md`):
   - Final status (`Completed` or `Superseded by <link to replacement repo>`).
   - Key lessons learned and reusable assets.
3. **Clean up live resources & secrets:**
   - Shut down unused hosting/databases (after taking a final backup if data matters).
   - Revoke or remove unused API keys and GitHub Actions secrets.
   - Close stale open issues/PRs with a polite closing note explaining the archive (only after Zak's approval).
4. **Update Portfolio Records:**
   - Move the repository to `Archived` in [portfolio/repository-inventory.md](../portfolio/repository-inventory.md).
   - Close any dedicated product GitHub Project board (never delete if history is useful—closing preserves all records).
5. **Archive on GitHub (Read-Only, Reversible — Requires Zak Approval):**
   ```bash
   gh repo archive zakshub/<repo-name> --yes
   ```
   *(Archiving locks the repository read-only while keeping 100% of code, issues, PRs, and history safely preserved and searchable.)*
