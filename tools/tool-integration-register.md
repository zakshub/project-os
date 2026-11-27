# Tool Integration Register & Assessment

> **Plain-English Rule:**  
> Start with **GitHub + Antigravity** (already active and free). Only adopt an optional tool when a specific product hits the stage that truly requires it. Never subscribe to paid services without Zak's explicit approval, and never introduce duplicate PM tools like Jira, Notion, Trello, or Slack without a clear team requirement.

**Last Reviewed:** 2026-11-27

---

## 1. Essential Core Stack (Active Now — \$0 Additional Cost)

| Tool | Role (Plain English) | Current Status | Setup / Auth Requirements |
| :--- | :--- | :--- | :--- |
| **GitHub Projects** | Central portfolio board (`Zakshub Portfolio`, Project #2) + select individual product boards | **Verified Active** | Requires `gh auth status` with `'project'` scope (`gh auth refresh -s project` via device flow). |
| **GitHub Actions** | Automated testing, linting, YAML validation, and builds on every push/PR | **Verified Active** (`workflow` scope active) | Uses free GitHub Actions minutes; keep workflows lightweight and fast to stay within free quota. |
| **Antigravity (CLI + Skills)** | Primary AI engineering, planning, research, and QA operator | **Verified Active** | Governed by global constitution + repo `AGENTS.md` + modular `SKILL.md` skills in `zakshub/project-os`. |
| **GitHub Secrets & Local `.env`** *(Secret Management)* | Safe storage for CI/deploy tokens and local development environment variables | **Verified Active** | Local `.env` always gitignored + documented in `.env.example`; CI secrets stored per-repo under *Settings → Secrets and variables → Actions*. |

---

## 2. Optional Project-Dependent Tools (Adopt Only When Needed)

| Tool Category | Recommended Option | When a Project Actually Needs It | Free-Tier / Cost Guidance | Integration Notes |
| :--- | :--- | :--- | :--- | :--- |
| **UI Wireframing & Prototypes** | **Figma** | Stage 05 on substantial UI/brand products (e.g., `grow-prod`, `sha`, `Zak Intelligence OS`) when reviewing visual layouts before coding saves rework. Not needed for CLI/backend-only tools. | Free Starter tier covers solo design files & prototypes. | Always ground Figma designs in `zakshub/designer` rules first; link Figma URLs inside `docs/UX_SPEC.md`. |
| **GPU / ML Experiments** | **Google Colab** | Stage 02/08 ML/audio/AI experiments requiring temporary cloud GPU (e.g., testing heavy Urdu TTS models for `voicecity` or neuroscience sims for `nlab`) when local GPU is unavailable. | Free tier (T4 GPU with session limits). | Never upload private user data or secrets to Colab notebooks; keep reproducible notebooks/scripts tracked in Git. |
| **Application Hosting** | **Static:** GitHub Pages / Cloudflare Pages<br>**Web/API:** Existing VPS (Docker Compose) or Render/Fly/Railway free/low tier | Stage 10–11 **only** for web/API apps meant to run online (`grow-prod`, `sha`, `mizan`, `zist`). **Not needed** for offline/local apps (`voicecity`, `mechwise`, `zirc-client`). | Prefer free static hosting or existing VPS before adding new monthly SaaS hosts. | Always document Staging + Production URLs and rollback steps in `docs/DEVELOPMENT.md` / deployment guide. |
| **Database Services** | **Local/Single-User:** SQLite<br>**Multi-User Web:** PostgreSQL (Docker on VPS or Supabase/Neon free tier) | Stage 06–08 when structured relational persistence is needed. | SQLite = \$0; Supabase/Neon free tiers work for low-traffic MVPs (watch pause/storage limits). | Version-control all schema migrations (Alembic / Prisma / SQL migrations); never store real DB files in Git. |
| **Error Monitoring** | **Sentry** (or structured server logs first) | Stage 11–12 **only** for live hosted web/mobile apps with real external users where unhandled runtime errors must alert you. | Sentry Developer Free tier (5K errors/month). | Scrub PII/secrets (`send_default_pii=False`) before enabling; start with structured logs during early prototypes. |
| **Uptime Monitoring** | **Better Stack** (or UptimeRobot) | Stage 11–12 **only** for live hosted web apps/APIs that users rely on being online 24/7. | Better Stack / UptimeRobot free tier (email alerts on `/health` checks). | Expose a lightweight unauthenticated `GET /health` endpoint returning `200 OK` (with no sensitive internals). |
| **Product Analytics** | **PostHog** (or privacy-friendly server counters) | Stage 12 **only** for public/multi-user products where you need funnel/usage insights to guide v1.1 improvements. Never add to private offline or sensitive personal tools. | PostHog free tier (1M events/month). | Never capture sensitive form inputs, medical/financial text, or personal identities; disable session recording unless explicitly approved. |
| **Backup Solutions** | **Automated DB dumps (`pg_dump`/SQLite snapshot) → encrypted off-host storage** (e.g., Cloudflare R2 free tier / encrypted GitHub-external backup bucket) | Stage 10–13 for **any** product holding irreplaceable user, financial, or operational data. | Cloudflare R2 (10 GB free) or scheduled local encrypted snapshots. | Never commit database backups with real personal data into Git repositories. Test restoring a backup at least once per quarter. |

---

## 3. Explicitly Avoided Duplicate Systems (Do Not Introduce)

| Avoided Tool | Why Excluded | Covered Instead By |
| :--- | :--- | :--- |
| **Jira / Linear / Asana / Trello** | Duplicates GitHub Issues & Projects, adds extra logins/cost, and disconnects tickets from PRs. | **GitHub Issues + GitHub Projects (`Zakshub Portfolio`)** |
| **Notion / Confluence** | Separates documentation from Git version history and makes it harder for Antigravity to inspect reliably. | **Markdown docs inside `zakshub/project-os` and each repo's `docs/`** |
| **Slack / Teams** | Unnecessary overhead for a solo owner + AI workflow. | **GitHub Issues, PR reviews, and Antigravity session reports** |
| **Separate Paid Secret Vaults (Vault/Doppler)** | Overkill until running a multi-developer production infrastructure. | **GitHub Actions Secrets + Host Env Vars + gitignored local `.env`** |
