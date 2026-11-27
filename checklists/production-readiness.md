# Production Readiness Checklist (18-Point Release Gate)

> **Plain-English summary:** Run this 18-point inspection during **Stage 10 (Staging Deployment)** before Zak approves **Stage 11 (Production Deployment)**. Mark each item **PASS**, **FAIL**, or **N/A (with a 1-line reason)**—for example, a purely offline local tool will mark Uptime Monitoring as `N/A (offline desktop app)`. Never skip an item silently!

---

## Product & Release Header
- **Project / Repo:** `<zakshub/repo-name>`
- **Target Release Tag:** `vX.Y.Z`
- **Review Date:** `YYYY-MM-DD`
- **Reviewer:** Zak + Antigravity

---

## The 18 Production Readiness Checks

| # | Area | Verification Criteria (Plain English) | Status (`PASS`/`FAIL`/`N/A`) | Evidence / Notes |
| :-: | :--- | :--- | :---: | :--- |
| **1** | **Functional correctness** | All V1 / Release Acceptance Criteria pass; automated test suite passes 100%; manual smoke test confirms every core user journey works end-to-end. | `[ ]` | |
| **2** | **Responsive UI** | Interface renders cleanly and remains usable across mobile (e.g., 375px), tablet, and desktop screens with no broken overflow or cut-off buttons. | `[ ]` | |
| **3** | **Accessibility considerations** | Readable text contrast, clear form labels, keyboard navigation, semantic headings, alt text on meaningful images, and proper RTL layout where Urdu is used (aligned with `zakshub/designer`). | `[ ]` | |
| **4** | **Performance** | Pages/screens load promptly, heavy operations show loading states without freezing the UI, and memory/CPU stay within target device or host limits. | `[ ]` | |
| **5** | **Security** | [Security & Privacy Checklist](./security-and-privacy.md) completed; HTTPS enforced for web services; dependency audit has no unresolved Critical vulnerabilities. | `[ ]` | |
| **6** | **Authentication and permissions** | Login, session expiry, role boundaries, and admin/owner gates verified on the server (unauthorized requests are rejected cleanly). | `[ ]` | |
| **7** | **Data validation** | Invalid, empty, oversized, or malformed user inputs and file uploads fail safely with clear, helpful plain-English messages. | `[ ]` | |
| **8** | **Error handling** | Unexpected failures (offline network, API timeout, missing file) degrade gracefully without crashing the app or exposing raw stack traces. | `[ ]` | |
| **9** | **Database migrations** | Schema migrations were tested cleanly on Staging, are version-controlled, and have a safe forward/recovery path (no unreviewed destructive drops). | `[ ]` | |
| **10** | **Backups and recovery** | Automated backups (or export/backup procedure for local apps) are configured, verified non-empty, and a restore path is documented and tested. | `[ ]` | |
| **11** | **Secrets management** | All production keys/tokens reside strictly in secure host/CI secret stores (zero secrets in Git, `.env.example` accurate, no dev keys reused in prod). | `[ ]` | |
| **12** | **Logging and monitoring** | Structured application logs capture errors cleanly without logging secrets or sensitive personal data; error tracking (e.g., Sentry free tier) configured if hosting for real users. | `[ ]` | |
| **13** | **Uptime monitoring** | Health check endpoint (`/health`) verified and connected to free uptime alerting (e.g., Better Stack free tier) for hosted services. | `[ ]` | |
| **14** | **Analytics** | Minimal, privacy-respecting usage analytics (e.g., PostHog free tier) configured *only* if needed for product learning—never tracking sensitive personal content. | `[ ]` | |
| **15** | **Deployment verification** | Staging deployment succeeded using the exact production build artifact and documented steps; post-deploy smoke test script is ready for Production. | `[ ]` | |
| **16** | **Rollback readiness** | Previous stable Release tag/image is recorded and rollback steps ([procedures/deployment-and-rollback.md](../procedures/deployment-and-rollback.md)) are verified ready to execute in minutes. | `[ ]` | |
| **17** | **Operating costs** | Expected monthly cost (hosting, DB, storage, AI APIs) is estimated, free-tier quotas/hard spend caps are set, and Zak approved any non-\$0 spend. | `[ ]` | |
| **18** | **Privacy and data protection** | Real user data boundaries, local/offline guarantees, data deletion expectations, and third-party API disclosures are accurate and enforced. | `[ ]` | |

---

## Final Release Decision
- **All Critical / High blockers resolved?** `[ ] Yes  [ ] No`
- **Zak Explicit Production Go-Live Approval:** `[ ] Approved (Date: YYYY-MM-DD)`
