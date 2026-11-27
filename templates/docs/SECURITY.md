# Security & Privacy Policy — <Project Name>

- **Owner:** Zak (`zakshub`)
- **Last Reviewed:** YYYY-MM-DD
- **Baseline Checklist:** [zakshub/project-os Security & Privacy Checklist](https://github.com/zakshub/project-os/blob/main/checklists/security-and-privacy.md)

---

## 1. Data & Privacy Boundaries
- **What data this app handles:**
- **Where data is stored:** (e.g., local SQLite only / PostgreSQL on private VPS)
- **External network calls / AI providers:** (e.g., None — 100% offline, OR explicit list of approved APIs)
- **What must NEVER be committed to Git:** `.env`, API keys, real user data, private databases, logs with PII.

## 2. Authentication & Access Control
- Describe who can access the app and how authorization is enforced.

## 3. Secrets Management
- Local secrets stay in gitignored `.env`.
- Deployment/CI secrets stay strictly in GitHub Actions Secrets or host environment configuration.

## 4. Reporting & Fixing Security Issues
- Open a private issue (or contact the repository owner directly for public repos—never publish active exploit details or credentials publicly).
- Security vulnerabilities are triaged as `P0-Critical` and fixed via a dedicated `fix/` branch with regression tests.
