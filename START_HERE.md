# Start Here: Daily Operating Guide for Zakshub Project OS

> **Who this guide is for:**  
> You (Zak) as the product owner and final decision-maker, managing all projects from one central GitHub system alongside ChatGPT, Figma, and Antigravity. Everything here is written in plain English so you can run daily work calmly and reliably without memorizing jargon.

---

## Essential Quick Links

### Central Portfolio (`Zakshub Portfolio` — GitHub Project #2)
- **Portfolio Home:** https://github.com/users/zakshub/projects/2
- **View 1 — Portfolio Roadmap (Timeline):** https://github.com/users/zakshub/projects/2/views/1
- **View 2 — Work Board (By Status):** https://github.com/users/zakshub/projects/2/views/2
- **View 3 — My Work (Assigned to You):** https://github.com/users/zakshub/projects/2/views/3
- **View 4 — Bugs and Risks (Active Risk Radar):** https://github.com/users/zakshub/projects/2/views/4
- **View 5 — Releases (Grouped by Target Version):** https://github.com/users/zakshub/projects/2/views/5

### Essential Project OS Documents
- **Glossary & Core Principles:** [docs/00-principles-and-glossary.md](./docs/00-principles-and-glossary.md)
- **Lifecycle Stages (01–13):** [lifecycle/README.md](./lifecycle/README.md)
- **Issue & Hierarchy Standards:** [standards/issue-creation-standards.md](./standards/issue-creation-standards.md)
- **Master GitHub Templates:** [templates/github/README.md](./templates/github/README.md)
- **New Project Creation:** [procedures/new-project-creation.md](./procedures/new-project-creation.md)
- **Project Onboarding:** [procedures/project-onboarding.md](./procedures/project-onboarding.md)
- **GitHub Projects Field Guide:** [procedures/github-projects-guide.md](./procedures/github-projects-guide.md)
- **Antigravity Operating Rules:** [antigravity/OPERATING_INSTRUCTIONS.md](./antigravity/OPERATING_INSTRUCTIONS.md)
- **Security & Privacy Checklist:** [checklists/security-and-privacy.md](./checklists/security-and-privacy.md)
- **Production Readiness Checklist:** [checklists/production-readiness.md](./checklists/production-readiness.md)
- **Deployment & Rollback:** [procedures/deployment-and-rollback.md](./procedures/deployment-and-rollback.md)
- **Tool Integration Register:** [tools/tool-integration-register.md](./tools/tool-integration-register.md)

---

## 1. How to Add a New Project to the Portfolio

1. Follow **[procedures/new-project-creation.md](./procedures/new-project-creation.md)** to create the repository and write a short **Product Brief** ([templates/docs/PRODUCT_BRIEF.md](./templates/docs/PRODUCT_BRIEF.md)).
2. Open **Zakshub Portfolio** (`https://github.com/users/zakshub/projects/2`).
3. If the project name is not yet in the **`Project`** dropdown field, open Project Settings → **`Project`** field → add the project name as a new option.
4. Click **+ Add item** at the bottom of the board and create a Portfolio summary item (e.g., `PORTFOLIO: <Project Name> — <Short Description>`), or link the project's first GitHub Issue (`#` → pick repo → pick issue).
5. Set its **`Project`**, **`Work Type`** (`Portfolio Item` or `Epic`), **`Phase`**, **`Status`**, **`Priority`**, and **`Risk`**.
6. Link the repository under Project Settings → **Manage access / Repositories** so issues from that repo are easy to connect. *(Do not create a separate project board unless the product grows to large multi-milestone scale; never modify Project #1).*

---

## 2. How to Create an Epic, Feature, User Story, Task, and Bug

Go to the product's GitHub repository → **Issues** → **New issue** and pick the exact form:

| Template | When to Use It | Title Prefix |
| :--- | :--- | :--- |
| **01. Epic** | Big multi-feature goal or major milestone (never use for a version tag like `v1.0.0`). | `EPIC:` |
| **02. Feature** | One distinct user-facing capability inside an Epic. | `FEATURE:` |
| **03. User Story** | One specific user need (`As a... I want... So that...`) with measurable Acceptance Criteria. | `STORY:` |
| **04. Task** | One concrete coding, docs, design, or ops step (use checkboxes inside for tiny Subtasks). | `TASK:` |
| **05. Bug Report** | Anything broken, crashing, or failing Acceptance Criteria. **Always track Bugs separately from Features/Tasks.** | `BUG:` |

After opening the issue, link it to **Zakshub Portfolio** in the right-hand **Projects** sidebar on GitHub.

---

## 3. How to Move Work Through `Status`

Every item moves left-to-right through these 7 statuses:

```text
Backlog  →  Ready  →  In Progress  →  In Review  →  Testing  →  Done
                           ↕
                        Blocked
```

- **`Backlog`:** Captured idea or future work — not ready to build yet.
- **`Ready`:** Clear goal + Acceptance Criteria written + no open blocker; safe for you or Antigravity to pick up next.
- **`In Progress`:** Actively being built on a short-lived feature branch.
- **`In Review`:** Pull Request is open with passing CI and waiting for your review/approval.
- **`Testing`:** Merged or deployed to staging for final QA / human verification (e.g., listening tests on Linux Mint).
- **`Blocked`:** Stuck waiting on an external decision, hardware test, or dependency. Always set **`Risk`** (`Medium` / `High` / `Critical`) and comment why it is blocked!
- **`Done`:** Merged to `main`, tests passed, repo docs updated, and Acceptance Criteria verified.

---

## 4. How to Set `Priority`, `Phase`, `Estimate`, `Release`, and `Risk`

| Field | How to Choose the Right Value |
| :--- | :--- |
| **`Priority`** | `P0-Critical` (drop everything / blocks release) · `P1-High` (core milestone work) · `P2-Medium` (normal queue) · `P3-Low` (nice to have). |
| **`Phase`** | Match the project's current lifecycle stage (`01-Idea` through `13-Maintenance`; see [lifecycle/README.md](./lifecycle/README.md)). |
| **`Estimate`** | T-shirt size: `XS` (<1h), `S` (2–4h), `M` (1–2 days), `L` (3–5 days), `XL` (>1 week — consider splitting into smaller stories/tasks). |
| **`Release`** | Target version or milestone label (e.g., `v0.1.0`, `v1.1.0`, `M4`). Setting `Release` automatically shows the item in View 5 (**Releases**). |
| **`Risk`** | `None`, `Low`, `Medium`, `High`, `Critical`. **Important rule for Bugs:** Always map `P3 → Low`, `P2 → Medium`, `P1 → High`, `P0 → Critical` so every open bug automatically appears in View 4 (**Bugs and Risks**). |

---

## 5. How to Use Each of the Five Portfolio Views

1. **[Portfolio Roadmap](https://github.com/users/zakshub/projects/2/views/1)** (`-status:Done`, grouped by `Project`, sorted by `Target Date`): High-level timeline across all active products. Use this to see big-picture sequence and deadlines.
2. **[Work Board](https://github.com/users/zakshub/projects/2/views/2)** (grouped by `Status`, sorted by `Priority`): Your operational command view showing everything in `Backlog`, `Ready`, `In Progress`, `In Review`, `Testing`, `Blocked`, and `Done`. *(Tip: You can switch layout between Table and Board columns anytime in the GitHub UI if you prefer draggable cards).*
3. **[My Work](https://github.com/users/zakshub/projects/2/views/3)** (`assignee:@me -status:Done`): Your personal focus list. Assign an item to yourself (`@zakshub`) only when you want it on your personal daily queue.
4. **[Bugs and Risks](https://github.com/users/zakshub/projects/2/views/4)** (`-status:Done risk:Low,Medium,High,Critical`, grouped by `Risk`): Your early-warning radar for defects, blockers, and risky items. Check this first every week.
5. **[Releases](https://github.com/users/zakshub/projects/2/views/5)** (`has:release`, grouped by `Release`): Release readiness tracker showing everything targeting `v0.1.0`, `v1.1.0`, `M4`, etc.

---

## 6. How to Start an Execution Task in Antigravity

1. Pick an issue in **`Ready`** (or ask Antigravity to plan issues first).
2. Give Antigravity a clear prompt with the repository and issue number:
   - **To build a feature or fix a bug:** *"Implement issue `#12` in `zakshub/voicecity` following `AGENTS.md` and `project-os-delivery`."*
   - **To break down a milestone into issues:** *"Use `project-os-issue-planning` to decompose Milestone 4 in `zakshub/grow-prod`."*
   - **To audit an unfamiliar repo before touching it:** *"Run `project-os-repo-audit` on `zakshub/<repo>`."*
   - **To check release safety:** *"Run `project-os-release-readiness` on `zakshub/<repo>` before tagging `v1.0.0`."*
   - **To summarize real progress:** *"Generate a status report using `project-os-status-report` for `zakshub/<repo>`."*
3. Antigravity works on a short-lived branch, runs real tests, updates the repo's own docs/status records, and opens a Pull Request for your review.

---

## 7. How ChatGPT, Antigravity, GitHub, Figma, and Project OS Work Together

| Tool | Exact Role in Your Workflow |
| :--- | :--- |
| **ChatGPT** | Brainstorming, product strategy, PRDs, architecture review, and second-opinion audits. |
| **Figma** | Visual wireframes, user flows, and UI prototypes (link Figma frames inside Issues and PRs; see [tools/tool-integration-register.md](./tools/tool-integration-register.md)). |
| **GitHub & Zakshub Portfolio** | Single source of truth for code, issues, Pull Requests, automated CI checks, releases, and cross-project tracking. |
| **Project OS (`zakshub/project-os`)** | Your private rulebook: lifecycle stages, master templates, checklists, CI starters, and Antigravity skills. |
| **Antigravity** | Your execution engineer: reads `AGENTS.md` + Project OS skills, implements issues on branches, runs tests, updates docs, and opens clean PRs. |

---

## 8. How to Review PRs and Merge Completed Work

Before clicking **Squash and merge** on any Pull Request:
1. Read the PR's **Plain-English Summary** and verify it links to the right Issue (`Closes #12`).
2. Check **Files changed** to confirm changes stay focused (no accidental source edits, no secrets, no audio/weights/credentials).
3. Verify all **GitHub Actions CI checks** are green (`✓`).
4. Confirm relevant repository docs/roadmap records were updated.
5. Click **Squash and merge** (keep history clean on `main`), then move the linked Portfolio item to **`Testing`** or **`Done`**.

---

## 9. How to Record Blockers, Risks, and Decisions

- **Blockers:** Move the Portfolio item's `Status` to **`Blocked`**, raise its **`Risk`** (`Medium` / `High` / `Critical`), and add a comment stating *what* is blocking it and *what* unblocks it.
- **Portfolio-level Risks:** Log recurring or cross-project risks in [docs/RISK_REGISTER.md](./docs/RISK_REGISTER.md) (or the repo's own risk/open-decisions doc).
- **Important Architecture / Product Decisions:** Record a short **ADR (Architecture Decision Record)** using [templates/docs/ADR-template.md](./templates/docs/ADR-template.md) so you never have to re-debate why a decision was made (see [standards/decision-records-and-risks.md](./standards/decision-records-and-risks.md)).

---

## 10. How to Close Work and Prepare Releases

1. **Closing a single Issue:** Confirm every Acceptance Criterion passes with real evidence → merge PR to `main` → move Portfolio `Status` to **`Done`**.
2. **Preparing a Release (e.g., `v0.1.0` or `v1.0.0`):**
   - Open **[View 5 — Releases](https://github.com/users/zakshub/projects/2/views/5)** and verify all items for that release are `Done`.
   - Complete **[checklists/security-and-privacy.md](./checklists/security-and-privacy.md)** and the 18-point **[checklists/production-readiness.md](./checklists/production-readiness.md)**.
   - Confirm staging verification and rollback steps ([procedures/deployment-and-rollback.md](./procedures/deployment-and-rollback.md)).
   - Tag the verified `main` commit (`git tag -a vX.Y.Z`) and publish plain-English GitHub Release notes ([procedures/release-management.md](./procedures/release-management.md)).

---

## Practical Daily & Weekly Workflows

### Daily Workflow (10 Minutes)
1. Open **[Work Board](https://github.com/users/zakshub/projects/2/views/2)** and **[My Work](https://github.com/users/zakshub/projects/2/views/3)**.
2. Check any open PRs waiting in **`In Review`** — review diffs/CI and squash-merge clean PRs.
3. Pick **1–2 top `Ready` items** (highest `Priority`), move them to **`In Progress`**, and hand them to Antigravity (or execute directly).
4. At the end of the session, ensure every finished item moved to **`In Review` / `Testing` / `Done`**, and any stuck item is marked **`Blocked`** with a clear comment.

### Weekly Review Workflow (20 Minutes — Every Weekend)
1. Open **[Bugs and Risks](https://github.com/users/zakshub/projects/2/views/4)**: review every `High` / `Critical` risk and `Blocked` item; decide the concrete unblock action.
2. Open **[Portfolio Roadmap](https://github.com/users/zakshub/projects/2/views/1)** and **[Releases](https://github.com/users/zakshub/projects/2/views/5)**: verify target dates, phases, and release scope are still realistic.
3. Promote next week's top 3–5 clear, well-defined items from **`Backlog`** → **`Ready`**.
4. Archive or close completed issues and ask Antigravity for a brief `project-os-status-report` on any active product that completed a milestone.
