# Zakshub Repository Inventory (Verified Baseline)

> **Why this file exists (in simple English):**  
> This is the master catalog of every accessible GitHub repository discovered during Phase 1 (2026-11-27), using the classification explicitly approved by Zak. Update this file whenever a new product starts, a paused project resumes, or an old project is archived.

**Baseline Audit Date:** 2026-11-27  
**Total Audited:** 75 repositories (including `zakshub/project-os`, 67 existing `zakshub` repos, 5 legacy `houseofzak` org repos, and 2 external collaborator repos)

---

## 0. Central Operating System (1 Repository)

| Repository | Visibility | Purpose | Classification |
| :--- | :--- | :--- | :--- |
| **`zakshub/project-os`** | Private | Central Project Operating System: lifecycle, procedures, standards, templates, checklists, tool register, and reusable Antigravity Skills. | **Core Operating System (Active)** |

---

## 1. Active Substantial Products (11 Repositories)

Subject to per-repo verification before Phase 5 rollout.

| # | Repository | Visibility | Primary Purpose | Stack | Default Branch | Current Lifecycle Stage | Notes / Open Work |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **`zakshub/voicecity`** | Public | Local-first personal Urdu/English/mixed voice cloning & speech studio | Python, JS, HTML, CSS | `main` | 08 Implementation / 09 QA | 13 docs, 12-candidate model evaluation |
| 2 | **`zakshub/grow-prod`** | Public | Official working workspace for new **GROW** career discovery deliverables | Docs → Implementation | `main` | 04 Requirements → 08 Impl | **6 open issues** (Milestone 4); companion to frozen `zakshub/grow` |
| 3 | **`zakshub/zirc-client`** | Public | Classic programmable desktop-first + TUI IRC client | Go, Makefile | `main` | 08 Implementation | 117 commits, CI & release workflows already present |
| 4 | **`zakshub/prodstud`** | Public | Focused image & video production app (Production Intelligence Engine / 170 Protocol) | Planning → MVP | `main` | 06 Architecture → 08 Impl | Has `AGENTS.md`, 1 open PR (`#1`); kept separate from `creative-production-studio` until differences are documented |
| 5 | **`zakshub/smai`** | Public | Python-first local multi-agent studio for faceless Instagram automation | Python, HTML | `main` | 08 Implementation | V2 stabilization; missing `AGENTS.md`, `docs/`, CI |
| 6 | **`zakshub/Zak-Intelligence-OS-Architecture-Planning`** | Private | **Flagship Zak Intelligence OS (v1.1.0)**: Windows 11 Desktop App + React 19/TS SPA + Python 24-skill orchestrator | Python, TS, React 19, PowerShell | `main` | 08 Implementation / 10 Staging | Active flagship ZOS; has Windows installer CI workflow |
| 7 | **`zakshub/nexus`** | Public | Personal security-conscious Android technical assistant & mobile terminal co-pilot (v0.12.0) | Kotlin / Android | `main` | 08 Implementation | Has `AGENTS.md`, `ANTIGRAVITY.md`, `android-ci.yml` |
| 8 | **`zakshub/straw`** | Public | Personal AI Business Operating System | JS, HTML, CSS | `main` | 03 Definition / 08 Impl | **Preserve 2 unpushed local commits** in `/root/2026-portfolio/straw` |
| 9 | **`zakshub/creative-production-studio`** | Private | Locally executable AI fashion filmmaking production studio | Next.js/TS + Python | `main` | 09 Testing & QA | Has `AGENTS.md`, 25 docs (92% M9, cloud media quota blocker); kept separate from `prodstud` |
| 10 | **`zakshub/mechwise`** | Private | 100% offline Windows 11/Android industrial machinery service intelligence | Python, JS, Android | `main` | 09 QA / 10 Staging | 126/126 offline tests, 1 open PR (`#18`), CI workflows present |
| 11 | **`zakshub/sabeen`** | Private | High-assurance personal intelligent assistant & contextual knowledge system | Python, Shell | `main` | 09 QA / 13 Maintenance | Post-release audit & hardening phase |

---

## 2. Active Early, Client & Creative Workspaces (3 Repositories)

Kept separately classified with lightweight, non-bloated treatment.

| # | Repository | Visibility | Purpose | Sub-Class | Current Stage |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 12 | **`zakshub/sha`** | Public | Website & brand design for *M. Shahnawaz Khan & Law Associates* | Active Client Website | 05 UX/UI Design → 08 Impl |
| 13 | **`zakshub/nlab`** | Public | **NeuroLab**: Browser computational neuroscience lab (*Drosophila* MaleCNS v1.0) | Active Early / Research | 02 Validation (M0 complete, awaiting M1 approval) |
| 14 | **`zakshub/multarc`** | Public | Canonical creative workspace for shared narrative/comics universe | Active Creative (Non-Software) | Creative World-Building |

---

## 3. Protected Canonical Intelligence & Reference Repositories (7 Repositories)

> **Strict Rule:** Do **not** modify `grow`, `designer`, `studio`, or `repo2skills` without Zak's separate explicit approval.

| # | Repository | Visibility | Role / Classification | Protection Rule |
| :-: | :--- | :--- | :--- | :--- |
| 15 | **`zakshub/designer`** | Public | Canonical UX/UI Design Intelligence (Sentinel Designer Brain) | **PROTECTED — No edits without explicit approval** |
| 16 | **`zakshub/studio`** | Public | Canonical Visual/Photographic Production Intelligence (170 Protocol) | **PROTECTED — No edits without explicit approval** |
| 17 | **`zakshub/repo2skills`** | Private | Extracted Antigravity Skills library (53 skills across 51 repos) | **PROTECTED — No edits without explicit approval** |
| 18 | **`zakshub/grow`** | Public | Original GROW source-of-truth baseline (all new work goes to `grow-prod`) | **PROTECTED / FROZEN — No edits without explicit approval** |
| 19 | **`zakshub/zos`** | Private | Earlier Zak Operating System & Design Factory v1.12/1.13 (has 1 open PR `#17`) | **Reference Project** (older ZOS; flagship is #6) |
| 20 | **`zakshub/zis`** | Public | Resilient Cognitive Operating Architecture | **Reference Project** |
| 21 | **`zakshub/pixelcoding`** | Public | Phone-friendly Pixel 7 Pro + GitHub Codespaces workspace config | **Utility / Environment Reference** |

---

## 4. Paused Substantial Projects (12 Repositories, Aug–Oct 2026)

Kept **Paused**. Do not promote automatically or apply heavy infrastructure unless Zak explicitly reactivates one.

- `zakshub/prode` (Public) — PRODE Company OS blueprint & sandbox
- `zakshub/zaxterlab` (Public) — Adaptive AI Company OS (multi-interface branches)
- `zakshub/medibot` (Public) — MediLoop medical video automation (`master` default, 5 open Dependabot PRs; already has `.github/` templates & CI)
- `zakshub/zedcu` (Public) — Zero-Budget Command Universe (3 open PRs `#1–#3`)
- `zakshub/heartbeat` (Private) — Human Pattern Intelligence workspace for Pakistani screen culture
- `zakshub/wise` (Public) — Pakistan Workplace Research Intelligence (`master` default, 1 open PR `#1`)
- `zakshub/codelift` (Public) — AI frontend code reconstructor & validator
- `zakshub/seo` (Public) — Autonomous Web Venture Operating System
- `zakshub/finbae` (Private) — Personal Financial Intelligence System backend
- `zakshub/taxbot` (Public) — Continuous Pakistan Income Tax & Wealth Statement engine (TY 2027)
- `zakshub/jobster` (Public) — Personal CareerBrain & Job Automation Agent
- `zakshub/zist` (Public) — Local-first Urdu content intelligence & publishing engine (Phase 14 VPS prep done)

---

## 5. Older Paused & Experimental Prototypes (10 Repositories, Feb–Aug 2026)

No project boards, no unsolicited templates:
- `zakshub/stockbot` (code on branch `feat/baileys-openai-stockbot`), `zakshub/mizan`, `zakshub/metabotism`, `zakshub/fos`, `zakshub/bob`, `zakshub/hrapp` (`staging` default), `zakshub/khoj`, `zakshub/lab.zuhaib.pro`, `zakshub/ai-fashion-engine` (`dfe` default), `zakshub/sibexp` (Private — linked to untouched GitHub Project #1).

---

## 6. Educational, Legacy Stubs & Empty Reserved Namespaces (24 Repositories)

- **Educational / Legacy Stubs (9 repos, 2022–2023):** `practise`, `ng-ai`, `tw`, `ng-veedoc`, `pulse`, `admin`, `10-projects`, `jsprojects`, `vfront`.
- **Empty Reserved Namespaces (15 repos, 0 commits, 0 KB):** `ai-automation`, `aimehfil`, `doctors`, `dosra-blog`, `dosra-such`, `frontend-playground`, `muselab`, `ng-practise`, `playground`, `practise-jonas`, `rwd`, `tree`, `zaks`, `zaks.github.io`, `zuhaib.pro`.

---

## 7. Out of Scope (7 Repositories — Strictly Untouched)

- **Legacy `houseofzak` organization (5 private repos, 2022–2023):** `houseofzak/veesitter`, `houseofzak/10-hours-10-projects`, `houseofzak/ng-test`, `houseofzak/git`, `houseofzak/playground`.
- **External Collaborator Repositories (2 private repos — NEVER MODIFY):** `syedusamaali-dev/music-admin-portal`, `syeddanishali80/srmac_web`.

---

## 8. Existing GitHub Projects Boards Register

| Board # | Board Name | Visibility | Role | Status / Rule |
| :---: | :--- | :--- | :--- | :--- |
| **#1** | `@zakshub's untitled project` | Private | Associated with `zakshub/sibexp` | **Untouched** (never rename or delete) |
| **#2** | **[Zakshub Portfolio](https://github.com/users/zakshub/projects/2)** | Private | Central Portfolio Board covering all active projects | **Configured & Verified (Phase 3):** 11 fields, 7 statuses, 5 views (Web UI grouping/sorting completed by Zak) |
