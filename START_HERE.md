# Start Here: Beginner-Friendly Project Operating Guide

> **Who this guide is for:**  
> You (Zak) as the product owner and decision-maker, working alongside AI assistants like Antigravity. You do **not** need to be an experienced software developer to run professional, reliable projects with this system.

---

## How Everything Fits Together (In 60 Seconds)

Think of building software like constructing a house:

| Construction Concept | What It Is in Your GitHub System | Where to Find It |
| :--- | :--- | :--- |
| **Master Blueprint & Rules** | This repository (`zakshub/project-os`) | You are reading it right now |
| **Company Master Whiteboard** | **Zakshub Portfolio** (GitHub Project #2) | Shows all active projects, priorities, dates, bugs, and releases in one place |
| **Individual House Folder** | Each product's GitHub Repository (e.g., `voicecity`, `grow-prod`) | Holds that product's code, docs, issues, and automated tests |
| **Work Tickets** | **GitHub Issues** (Epic, Feature, User Story, Task, Bug) | Every piece of work has a clear description and "done" checklist |
| **Draft Room Before Locking Changes** | **Feature Branch + Pull Request (PR)** | Changes are built safely in a separate branch and checked before joining `main` |
| **Safety Inspector** | **GitHub Actions (CI)** + Testing Checklist | Automatically runs tests so broken code does not sneak into `main` |
| **Official Handover Version** | **Git Tag & GitHub Release** (e.g., `v1.0.0`) | Marks a tested milestone you can safely deploy or roll back to |

---

## Common Everyday Workflows

### 1. "I have a brand-new product idea"
1. Follow **[procedures/new-project-creation.md](./procedures/new-project-creation.md)**.
2. Start at **Stage 01 (Idea Capture)** and write a short **Product Brief** (using [templates/docs/PRODUCT_BRIEF.md](./templates/docs/PRODUCT_BRIEF.md)).
3. Do **not** rush into coding on Day 1! Validate the problem first (Stage 02), define what version 1 includes and excludes (Stage 03), and sketch user flows before building.
4. Only create a dedicated GitHub Project board once the product has real multi-milestone scope. Until then, track it on **Zakshub Portfolio**.

### 2. "I want to pick up an existing repository"
1. Follow **[procedures/existing-project-assessment.md](./procedures/existing-project-assessment.md)**.
2. Ask Antigravity to inspect the repo's current code, docs, open PRs, and issues first—**before** changing anything.
3. Confirm its classification (Active, Early, Reference, or Paused) in **[portfolio/classification-system.md](./portfolio/classification-system.md)**.
4. If it is an Active product, onboard it using **[procedures/project-onboarding.md](./procedures/project-onboarding.md)**.

### 3. "I want Antigravity to build a feature or fix a bug"
1. Create (or ask Antigravity to draft) a **GitHub Issue** using the right template (`Feature`, `User Story`, `Task`, or `Bug`) with clear **Acceptance Criteria** (what must be true for you to call it finished).
2. Tell Antigravity the issue number (e.g., *"Implement issue #12 in `grow-prod`"*).
3. Antigravity will follow the **14-step delivery workflow** in **[antigravity/OPERATING_INSTRUCTIONS.md](./antigravity/OPERATING_INSTRUCTIONS.md)**:
   - Read the repo's `AGENTS.md` and docs.
   - Share a short plan for big changes before editing.
   - Work on a short-lived Git branch (not directly on `main`).
   - Run real tests and report honest pass/fail results.
   - Open a Pull Request so you can review and approve before merging.

### 4. "I want to check the status of all my projects"
1. Open the **Zakshub Portfolio** board (`https://github.com/users/zakshub/projects/2`).
2. Switch between the 5 built-in views:
   - **Portfolio Roadmap:** Timeline of projects and milestones.
   - **Work Board:** Cards grouped by status (`Backlog` → `Ready` → `In Progress` → `In Review` → `Testing` → `Blocked` → `Done`).
   - **My Work:** Everything assigned to you right now.
   - **Bugs and Risks:** Active defects and high-risk items needing attention.
   - **Releases:** Work grouped by target version release.

### 5. "I am ready to launch a product to real users"
1. Never skip straight from coding to production.
2. Walk through **[checklists/security-and-privacy.md](./checklists/security-and-privacy.md)** and the 18-point **[checklists/production-readiness.md](./checklists/production-readiness.md)**.
3. Test on Staging first (Stage 10), confirm you know how to undo the release (**[procedures/deployment-and-rollback.md](./procedures/deployment-and-rollback.md)**), then explicitly approve Production Deployment (Stage 11).

---

## Confused by a Technical Term?

Check the plain-English glossary in **[docs/00-principles-and-glossary.md](./docs/00-principles-and-glossary.md)**. Every word like *branch*, *pull request*, *CI*, *staging*, *epic*, *rollback*, and *secret* is explained without jargon.
