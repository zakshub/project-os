# Procedure: Monitoring and Maintenance

> **Plain-English summary:** Software ages quickly if left unattended—dependencies get security patches, APIs change, certificates expire, and free tiers fill up. This simple cadence keeps live products reliable with minimal effort.

---

## 1. What to Monitor (Only What Applies to the Product)

| Area | Local / Offline App (e.g., `voicecity`, `mechwise`) | Hosted Web / API Product (e.g., `grow-prod`, `mizan`, `hrapp`) |
| :--- | :--- | :--- |
| **Uptime** | Not needed | Free uptime monitor (e.g., Better Stack free tier or UptimeRobot) checking `/health` every 3–5 minutes |
| **Error Tracking** | Structured local log files (rotating, no secrets/PII logged) | Structured server logs + optional Sentry free tier when serving real users |
| **Backups** | Export/backup local SQLite/data folder before upgrades | Automated daily database backup + periodic restore test |
| **Operating Costs** | Check local disk/GPU/API spend (if any external APIs exist) | Monthly review of hosting, database, and AI API spend against budget cap |
| **Security & Dependencies** | Periodic dependency audit (`pip-audit` / `npm audit` / Dependabot) | GitHub Dependabot alerts enabled + monthly patch cycle |

---

## 2. Practical Maintenance Cadence

### Weekly (5–10 minutes for active live products)
- Open **Zakshub Portfolio → Bugs and Risks** view and triage any new bugs or high-risk items.
- Check uptime/error notifications (for hosted products).
- Review any open Pull Requests so branches do not go stale.

### Monthly (15–30 minutes per active product)
- Review and test open dependency / security update PRs (like Dependabot).
- Check free-tier quota usage and hosting/API billing so there are zero surprise charges.
- Verify backups ran cleanly (and test restoring a backup to a safe test environment at least once per quarter).
- Update `PROJECT_STATUS.md` and `portfolio/repository-inventory.md` if any active product should shift to `Paused`.

### Before Major Upgrades (OS, Runtime, or Framework Upgrades)
- Create a short-lived branch (`chore/upgrade-python-313`), run the full test suite, test on Staging, and release via Pull Request—never upgrade production libraries directly on a live server.

---

## 3. Handling Live Incidents (Simple 4-Step Rule)
1. **Stabilize first:** Roll back or disable the broken feature if users are impacted.
2. **Capture evidence:** Save the exact error message, timestamp, and reproduction steps (redact any secrets/personal data).
3. **Fix properly:** Open a `Bug` issue, add a regression test reproducing the bug, fix it on a `fix/` branch, verify tests pass, and ship a patch release (`v1.0.1`).
4. **Prevent recurrence:** Update checklists or CI tests if a gap allowed the bug through.
