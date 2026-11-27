# Stages 07–08: Development Preparation & Implementation

> **Plain-English summary:** Set up a clean, safe workshop first (repo rules, templates, automated checks, and clear tickets), then build features step by step on branches with verified tests.

---

## Stage 07: Development Preparation

- **Purpose:** Prepare the repository, development environment, automated safety checks, and actionable backlog so implementation runs smoothly without chaos or drift.
- **Required Activities:**
  1. Create or verify the GitHub repository with `main` as the default branch (see [procedures/new-project-creation.md](../procedures/new-project-creation.md) or [procedures/project-onboarding.md](../procedures/project-onboarding.md)).
  2. Add `README.md`, `AGENTS.md` (linking back to `zakshub/project-os`), `docs/DEVELOPMENT.md`, `.env.example`, and `.gitignore`.
  3. Install tailored `.github/ISSUE_TEMPLATE/` forms, `.github/PULL_REQUEST_TEMPLATE.md`, and a baseline CI workflow (`.github/workflows/ci.yml`) that runs lint/build/tests on PRs.
  4. Configure branch protection on `main` where supported (require PR review and passing checks).
  5. Break Milestone 1 / V1 scope into structured GitHub Issues (`Epic → Feature → User Story → Task → Subtask`) and link them to **Zakshub Portfolio** (and the product's individual board if it has one).
- **Expected Deliverables:**
  - Working skeleton repository with passing baseline CI.
  - `AGENTS.md` and `docs/DEVELOPMENT.md` (verified local run & test commands).
  - Seeded GitHub Issues for the first implementation milestone connected to GitHub Projects.
- **Responsible Role:** Antigravity prepares repo scaffolding, CI, and draft issues; Product Owner (Zak) reviews priorities and approves the milestone backlog.
- **GitHub Work Items:**
  - `Epic`: `EPIC: Stage 07 — Development Preparation`
  - First milestone `Epics`, `Features`, `User Stories`, and `Tasks` moved into `Backlog` / `Ready` (`Phase = 07-DevPrep`).
- **Completion Criteria:**
  - A fresh developer or Antigravity session can clone the repo, read `AGENTS.md` and `DEVELOPMENT.md`, and run tests cleanly.
  - Baseline CI workflow passes on `main`.
  - Milestone 1 issues have clear Acceptance Criteria and are visible on GitHub Projects.
- **Required Approvals:** **Zak Milestone Backlog Approval** before starting Stage 08 (Implementation).

---

## Stage 08: Implementation

- **Purpose:** Build V1 features incrementally in small, reviewable, tested slices—always keeping `main` clean and working.
- **Required Activities:**
  1. Follow all 14 steps in [antigravity/OPERATING_INSTRUCTIONS.md](../antigravity/OPERATING_INSTRUCTIONS.md) for every development task.
  2. Pick a `Ready` GitHub Issue and move it to `In Progress`.
  3. Create a short-lived feature branch from `main` (e.g., `feat/12-add-audio-import`, `fix/18-handle-empty-wav`).
  4. Write clean, modular code matching the architecture—never mix unrelated changes into one branch.
  5. Write automated unit/integration tests alongside the feature code.
  6. Update relevant documentation (`README.md`, `DEVELOPMENT.md`, `PROJECT_STATUS.md`, or ADRs) in the same branch.
  7. Run all local tests, linters, and build checks and confirm they pass.
  8. Open a Pull Request linking the Issue (`Closes #12`), fill out the PR template, move the issue to `In Review`, verify CI passes, and merge to `main` after review.
- **Expected Deliverables:**
  - Working, tested code merged cleanly into `main` via reviewed Pull Requests.
  - Automated tests covering core logic and regression scenarios.
  - Up-to-date project documentation and status tracker.
- **Responsible Role:** Antigravity implements, tests, and opens PRs; Product Owner (Zak) reviews outcomes and approves PR merges for key milestones.
- **GitHub Work Items:**
  - `Features`, `User Stories`, `Tasks`, `Subtasks`, and `Bugs` moving through `Ready → In Progress → In Review → Testing → Done` (`Phase = 08-Implementation`).
- **Completion Criteria:**
  - All V1 `Must-Have` issues meet their Acceptance Criteria.
  - Automated CI checks are green on `main`.
  - No critical (`P0`/`P1`) bugs or uncommitted breaking changes remain open.
- **Required Approvals:** PR review approvals during implementation; **Zak Feature-Complete Sign-Off** to advance to Stage 09 (Testing & QA).
