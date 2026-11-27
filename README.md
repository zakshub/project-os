# Zakshub Project Operating System (`project-os`)

> **What this repository is (in simple English):**  
> This is the central instruction manual, toolkit, and quality checklist for **every software project under `zakshub`**. Instead of reinventing how to plan, build, test, and launch each new idea, every project follows this shared playbook—scaled up for big products and kept lightweight for small projects.

**Repository Visibility:** Private  
**Owner:** Zak (`zakshub`)  
**Central Tracking Platform:** GitHub Projects — **Zakshub Portfolio** (`https://github.com/users/zakshub/projects/2`)  
**Default Branch:** `main`

---

## Start Here If You Are New to Software Delivery

If you want a simple, plain-English walkthrough of how to take an idea from a quick note all the way to a live product without getting lost in developer jargon, read **[START_HERE.md](./START_HERE.md)** first.

---

## What Lives Inside `project-os`

| Folder / File | Purpose (Plain English) |
| :--- | :--- |
| **[START_HERE.md](./START_HERE.md)** | Beginner-friendly step-by-step guide to running any project from Idea to Live Product. |
| **[AGENTS.md](./AGENTS.md)** | Operating rules for Antigravity and AI coding assistants working inside this repository. |
| **[docs/](./docs/README.md)** | Core project management principles, plain-English glossary, risk register, and Architecture Decision Records (ADRs). |
| **[lifecycle/](./lifecycle/README.md)** | The 13-stage product lifecycle from **01. Idea Capture** to **13. Maintenance & Evolution**, with size/risk scaling. |
| **[portfolio/](./portfolio/README.md)** | How repositories are classified (Active, Early/Client/Creative, Reference, Paused, Experimental, Educational, Empty) and the living repository inventory. |
| **[procedures/](./procedures/README.md)** | Step-by-step runbooks: creating new projects, onboarding existing repos, configuring GitHub Projects, releasing, deploying, rolling back, monitoring, reporting, and archiving. |
| **[standards/](./standards/README.md)** | Rules for GitHub Issues & work hierarchy, Git branching & Pull Requests, Testing & QA, and Decisions & Risks. |
| **[checklists/](./checklists/README.md)** | Actionable sign-off gates for **Security & Privacy** and the **18-point Production Readiness Checklist**. |
| **[tools/](./tools/README.md)** | Register of essential vs. optional tools (free-tier first, zero unnecessary subscriptions). |
| **[templates/](./templates/README.md)** | Copy-ready GitHub Issue Forms, Pull Request templates, and project documentation templates. |
| **[antigravity/](./antigravity/README.md)** | Reusable operating instructions, starter `AGENTS.md`, and modular Antigravity Skills (`SKILL.md`). |
| **[scripts/](./scripts/README.md)** | Automated validation script verifying YAML templates, links, and skill metadata. |

---

## The 13-Stage Lifecycle at a Glance

```text
01 Idea Capture ──▶ 02 Research & Validation ──▶ 03 Product Definition
       ──▶ 04 Requirements & User Journeys ──▶ 05 UX & UI Design
       ──▶ 06 Technical Architecture ──▶ 07 Development Preparation
       ──▶ 08 Implementation ──▶ 09 Testing & QA ──▶ 10 Staging Deployment
       ──▶ 11 Production Deployment ──▶ 12 Launch & Monitoring
       ──▶ 13 Maintenance & Evolution
```

Full stage definitions, deliverables, approvals, and scaling rules are in **[lifecycle/README.md](./lifecycle/README.md)**.

---

## Core Rules Every Project Follows

1. **GitHub is the single source of truth.** Issues track work, Pull Requests review changes, GitHub Projects track progress, and GitHub Releases mark versions.
2. **One stable `main` branch.** Work happens on short-lived feature branches and merges through Pull Requests—never long-lived `MVP`, `V1`, or `Enterprise` branches.
3. **Never claim done without verification.** Every task must show real test/check evidence before closing.
4. **Right-sized process.** Small projects use a lightweight subset of documents; substantial products use the full lifecycle and checklists.
5. **Protected canonical repositories.** Core intelligence repos (`designer`, `studio`, `repo2skills`), frozen baselines (`grow`), and external collaborator repos are never modified without explicit owner approval.
6. **Human approval for high-risk actions.** Production deployments, irreversible database changes, paid services, and repository deletions always require Zak's explicit approval.

---

## Automated Verification

Every push and pull request in `project-os` runs `.github/workflows/validate-project-os.yml`, which executes `python3 scripts/validate_repo.py` to check:
- All YAML issue templates parse cleanly.
- All Antigravity `SKILL.md` files have valid frontmatter (`name` and `description`).
- All internal Markdown file links resolve to real files.
- No empty placeholder directories or accidental secret patterns exist.
