# Project Management Principles & Plain-English Glossary

> **Why this file exists:**  
> Good software delivery is mostly clear thinking, small verified steps, and honest reporting. This page explains the 10 principles behind your Project Operating System and translates common developer jargon into everyday English.

---

## Part 1: The 10 Operating Principles

1. **Evidence Over Assumptions**  
   Never guess whether a file exists, a test passes, or a problem is real. Inspect first, run real checks, and report exact verified results.
2. **Right-Sized Process (Zero Bloat)**  
   A small client website or early experiment does not need enterprise bureaucracy. Documentation and tracking scale to the **size and risk** of the project.
3. **One System of Record (GitHub-Native)**  
   Code, issues, discussions, reviews, boards, automation, and releases all live in GitHub. Do not split work across Jira, Notion, Trello, or disconnected spreadsheets without a compelling reason.
4. **Clear Hierarchy of Work**  
   Every piece of work has a clear place: `Project → Phase → Epic → Feature → User Story → Task → Subtask`. Bugs are tracked separately so defects never hide inside feature work. Releases mark versions—they are **not** Epics.
5. **Validate Before Building**  
   Spend hours validating the problem and product scope (Stages 01–04) to avoid wasting weeks building the wrong software.
6. **Design With Canonical Intelligence**  
   UX/UI work consults `zakshub/designer` (Sentinel Designer Brain) and visual/photographic asset production consults `zakshub/studio` under the Designer–Studio Contract. Never settle for generic AI layouts or visuals.
7. **Safe, Small, Reversible Changes**  
   Keep `main` always clean and working. Make changes in short-lived branches, review them in Pull Requests, and keep a tested rollback path before deploying to real users.
8. **Human Owner Makes Final Decisions**  
   AI agents propose, plan, implement, and verify—but Zak approves scope, architecture, design direction, production deployments, paid services, and destructive actions.
9. **Security & Privacy Built In (Not Bolted On)**  
   Never commit API keys, tokens, or personal data. Follow least-privilege permissions and fail closed when safety gates are unmet.
10. **Free-Tier First & Cost Conscious**  
    Use included GitHub capabilities and reliable free tiers before paying for extra tools. Only add monitoring, analytics, or hosting services when a real project actually needs them.

---

## Part 2: Plain-English Software Delivery Glossary

| Term | Plain-English Meaning |
| :--- | :--- |
| **Repository (Repo)** | A project's master folder on GitHub holding its code, documents, and full edit history. |
| **Branch (`main` vs Feature Branch)** | `main` is the clean, trusted version of your project. A **feature branch** is a temporary copy where you build and test one change safely before merging it back into `main`. |
| **Commit** | A saved snapshot of changes with a short message describing *what* changed and *why*. |
| **Pull Request (PR)** | A formal proposal to merge changes from a feature branch into `main`. It shows exact line-by-line differences, runs automated checks, and lets you review before approving. |
| **GitHub Issue** | A tracked work ticket (an Epic, Feature, User Story, Task, or Bug) with a unique number (like `#12`) and clear completion rules. |
| **Acceptance Criteria** | A plain-English checklist inside an Issue describing exactly what must work for you to accept the task as **Done**. |
| **GitHub Project (Board)** | A visual planning board and roadmap table that pulls GitHub Issues together so you can track Status, Priority, Dates, and Releases across one or many repositories. |
| **Epic / Feature / Story / Task / Subtask** | Zoom levels of work: **Epic** = big initiative; **Feature** = user-visible capability; **User Story** = one user need ("As a user, I want..."); **Task** = concrete engineering step; **Subtask** = small checklist piece inside a task. |
| **Bug** | Something that is broken or behaves differently from what was agreed. Tracked separately from new features. |
| **Release & Git Tag (`v1.0.0`)** | A labeled, permanent snapshot of `main` ready for users (e.g., `v1.0.0`). Releases are **milestones of shipped software**, not Epics. |
| **CI (Continuous Integration / GitHub Actions)** | Automated robots on GitHub that automatically run tests and checks every time code is pushed or a Pull Request is opened. |
| **Staging Environment** | A private dress-rehearsal copy of your live app where you test everything before real users see it. |
| **Production Environment** | The real, live version of your software used by actual users. |
| **Rollback** | Quickly switching Production back to the last known working Release if a new deployment causes a problem. |
| **Secret / Environment Variable** | Sensitive values like API keys or database passwords kept outside Git code (in `.env` locally or GitHub Secrets in CI). |
| **ADR (Architecture Decision Record)** | A short 1-page note recording an important technical or product decision, the options considered, and *why* that choice was made. |
| **Antigravity Skill (`SKILL.md`)** | A small, reusable instruction package that teaches Antigravity how to execute one specific workflow reliably across any repository. |
