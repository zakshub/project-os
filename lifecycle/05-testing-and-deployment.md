# Stages 09–11: Testing & QA, Staging Deployment & Production Deployment

> **Plain-English summary:** Prove the whole product works end-to-end, rehearse the launch on a private Staging copy first, and only deploy to real users after explicit approval and a tested rollback plan.

---

## Stage 09: Testing & QA

- **Purpose:** Independently verify that the complete system works accurately, handles errors safely, looks right across screen sizes, meets accessibility expectations, and protects user data.
- **Required Activities:**
  1. Execute the full automated test suite (unit, integration, end-to-end where applicable) and confirm 100% pass rate (see [standards/testing-and-qa.md](../standards/testing-and-qa.md)).
  2. Perform structured manual QA across every V1 user journey (happy paths + failure/edge cases).
  3. Verify responsive UI (mobile + desktop viewports) and accessibility basics (labels, contrast, keyboard focus, RTL where relevant).
  4. Complete the [checklists/security-and-privacy.md](../checklists/security-and-privacy.md) audit (secrets check, input validation, auth/permissions, dependency vulnerability check).
  5. Log every defect found as a separate `Bug` issue—never hide bugs inside comments or ignore failing checks.
  6. Fix all release-blocking (`Critical` / `High`) bugs and re-verify.
- **Expected Deliverables:**
  - Passing CI test run on `main`.
  - Written QA & Test Summary (recorded in PR/Issue or `docs/TEST_REPORT.md` for Medium/Large projects) reporting exact commands run and actual results.
  - Completed Security & Privacy checklist.
- **Responsible Role:** Antigravity executes automated checks, QA scripts, and security audits; Product Owner (Zak) performs user acceptance testing (UAT) on real flows.
- **GitHub Work Items:**
  - `Epic`: `EPIC: Stage 09 — Testing & QA`
  - Separate `Bug` issues for any discovered defects (`Work Type = Bug`, `Phase = 09-QA`).
- **Completion Criteria:**
  - Zero open `Critical` or `High` bugs blocking the release.
  - All automated tests and build checks pass without skipped/faked results.
  - Security & Privacy checklist signed off.
- **Required Approvals:** **Zak QA / UAT Sign-Off** before advancing to Stage 10.

---

## Stage 10: Staging Deployment

> *(Note: For purely local/offline desktop or CLI tools like `voicecity` or `mechwise`, "Staging" means installing and testing the exact packaged release artifact on a clean local test profile or test machine.)*

- **Purpose:** Rehearse the exact production deployment, environment configuration, database migrations, and smoke tests in a safe staging environment before real users are exposed.
- **Required Activities:**
  1. Deploy the release candidate build from `main` to Staging (or clean package install for local/desktop/mobile apps) using [procedures/deployment-and-rollback.md](../procedures/deployment-and-rollback.md).
  2. Verify environment variables, secrets management, database migrations, and backup creation on Staging.
  3. Run post-deployment smoke tests on every critical user flow.
  4. Walk through all 18 items of [checklists/production-readiness.md](../checklists/production-readiness.md) and confirm rollback steps are documented and tested.
- **Expected Deliverables:**
  - Live, verified Staging deployment (or verified clean release package).
  - Completed 18-point Production Readiness Checklist with evidence for each item (or explicit N/A justification where a capability does not apply).
  - Tested rollback instructions.
- **Responsible Role:** Antigravity prepares deployment artifacts, migration checks, and readiness verification; Product Owner (Zak) reviews Staging and approves live deployment.
- **GitHub Work Items:**
  - `Task`: `TASK: Deploy & Verify Release vX.Y.Z on Staging` (`Phase = 10-Staging`, `Release = vX.Y.Z`).
- **Completion Criteria:**
  - Staging matches production configuration closely and passes all smoke tests.
  - Production Readiness Checklist passes with no unresolved Critical/High risks.
  - Rollback procedure is ready.
- **Required Approvals:** **Explicit Zak Production Go-Live Approval** (mandatory—agents never deploy to production autonomously).

---

## Stage 11: Production Deployment

- **Purpose:** Release the verified version safely to production users, create an immutable GitHub Release tag, and confirm live health immediately.
- **Required Activities:**
  1. Take a verified pre-deployment database/data backup (if the app stores production data).
  2. Tag `main` with a Semantic Version (e.g., `v1.0.0`) and create a GitHub Release with plain-English release notes (see [procedures/release-management.md](../procedures/release-management.md)).
  3. Execute the approved deployment steps from [procedures/deployment-and-rollback.md](../procedures/deployment-and-rollback.md).
  4. Run immediate production smoke tests (login, core action, health endpoint, error logs).
  5. If any critical check fails, execute the rollback procedure immediately and log a `Bug` issue.
- **Expected Deliverables:**
  - Published Git Tag & GitHub Release (`vX.Y.Z`).
  - Live production deployment verified with smoke test evidence.
  - Updated `PROJECT_STATUS.md` and **Zakshub Portfolio** status.
- **Responsible Role:** Product Owner (Zak) authorizes and supervises; Antigravity assists with release notes, tagging, and verification checks as authorized.
- **GitHub Work Items:**
  - GitHub Release (`vX.Y.Z`) + closing deployment `Task` (`Phase = 11-Production`, `Release = vX.Y.Z`).
- **Completion Criteria:**
  - Production smoke tests pass with real evidence.
  - Release tag and changelog are published on GitHub.
  - Rollback version is known and preserved.
- **Required Approvals:** **Zak Confirmation** that production verification passed and release is live.
