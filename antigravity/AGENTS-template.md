# AGENTS.md — Operating Rules for `<Project Name>`

> **Project Operating System:** This repository follows **[zakshub/project-os](https://github.com/zakshub/project-os)** (Private).  
> Follow all 14 steps of `zakshub/project-os/antigravity/OPERATING_INSTRUCTIONS.md` for every development task.

---

## 1. Project Identity & Boundaries
- **Purpose:** `<1–2 sentence plain-English description>`
- **Classification:** Active Substantial Product *(or Active Early / Client / Creative)*
- **Default Branch:** `main` (use short-lived feature branches + Pull Requests; never rewrite history)
- **Strict Project Constraints:** `<e.g., 100% offline runtime / $0 spend limit / private data isolation / Urdu RTL required>`

## 2. Mandatory Reading Order
1. [README.md](./README.md)
2. `[docs/PRODUCT_BRIEF.md or PRD.md]`
3. `[docs/ARCHITECTURE.md]`
4. `[docs/DEVELOPMENT.md]`
5. `[docs/PROJECT_STATUS.md]`

## 3. Verified Local Commands
```bash
# Install dependencies
<exact install command>

# Run locally
<exact run command>

# Run tests & quality checks
<exact test command>
```

## 4. Design & Visual Intelligence (If UI or Visuals Apply)
- **UX/UI decisions:** Consult `/root/.intelligence/designer` (`zakshub/designer`) before designing or modifying interfaces.
- **Photographic / visual assets:** Consult `/root/.intelligence/studio` (`zakshub/studio`) under the Designer–Studio Contract.

## 5. Safety & Verification Rules
- Never modify application logic solely for documentation/PM chores.
- Never commit secrets, `.env` files, or real personal user data.
- Never deploy to production or run irreversible database changes without Zak's explicit approval.
- Never claim completion until real test commands pass after your final edit and exact results are reported.
