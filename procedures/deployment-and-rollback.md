# Procedure: Deployment and Rollback

> **Plain-English summary:** Never deploy untested code straight to real users, and never deploy without knowing how to undo it in under 5 minutes if something breaks.

> **Hard Safety Rule:**  
> **AI agents must NEVER deploy to Production or run irreversible database migrations without Zak's explicit approval.**

---

## Part 1: Staging Deployment (Stage 10 — Dress Rehearsal)

1. Confirm all target PRs are merged into `main` and CI is green on `main`.
2. Confirm [checklists/security-and-privacy.md](../checklists/security-and-privacy.md) has no failing items.
3. Verify environment variables and secrets on Staging match expected keys (never reuse production database credentials on Staging).
4. If database schema changes exist:
   - Inspect the migration SQL/script first.
   - Verify whether it is backward-compatible and reversible.
   - Run the migration on Staging first and verify data integrity.
5. Deploy the release candidate commit from `main` to Staging (or install the exact release binary/package on a clean test device for local/desktop/mobile apps).
6. Run the Staging Smoke Test:
   - App starts cleanly with zero fatal errors in logs.
   - Core user journey #1 works end-to-end.
   - Auth/permissions enforce boundaries properly (if applicable).
   - Health check endpoint responds `200 OK` (for web/API services).
7. Complete [checklists/production-readiness.md](../checklists/production-readiness.md) and request Zak's explicit Production Go-Live approval.

---

## Part 2: Production Deployment (Stage 11 — Only After Approval)

1. **Take a verified backup first** (for any app with a production database or persistent user storage). Confirm the backup file exists and is non-empty.
2. **Record the last known good release tag** (e.g., `v1.0.0`) so you can roll back instantly if needed.
3. **Create the new Git tag & GitHub Release** (see [procedures/release-management.md](./release-management.md)).
4. **Deploy the exact tagged commit** to Production (never deploy unpushed local edits).
5. **Run immediate Production Smoke Tests** (within 5 minutes of deployment):
   - Application loads and core workflow succeeds.
   - Logs show no crash loops, 500 error spikes, or missing secrets.
   - External integrations (if any) connect normally.
6. **Monitor closely for 24 hours** (Stage 12) before declaring the release completely stable.

---

## Part 3: Emergency Rollback Procedure

Trigger a rollback immediately if Production experiences: startup crash, broken login/auth, data corruption risk, critical security exposure, or broken primary workflow that cannot be fixed safely within minutes.

1. **Stop any further deploys.**
2. **Revert Production to the previous known-good release tag/image** (e.g., redeploy `v1.0.0` via your host's rollback button, Docker image tag, or GitHub Actions release re-run).
3. **Database rollback rule:**
   - Never run destructive `DROP` or unverified down-migrations blindly in a panic.
   - If the schema change was additive (backward-compatible), rolling back the application code alone usually restores service safely.
   - If data was corrupted, restore from the pre-deployment backup taken in Step 1 (with Zak's explicit confirmation).
4. **Verify service recovery** by re-running the smoke tests on the rolled-back version.
5. **Record the incident:** Open a `P0-Critical` `Bug` issue describing what failed, what restored service, and what automated test will prevent a repeat.
