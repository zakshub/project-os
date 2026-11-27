# GitHub Issue & Pull Request Templates (`templates/github/`)

> **Why this folder exists (in simple English):**  
> When you click **New Issue** or open a **Pull Request** on GitHub, these canonical master templates automatically show clean fill-in-the-blank forms so nothing important (Acceptance Criteria, Portfolio Risk, reproduction steps, or test evidence) gets forgotten.

---

## Included Canonical Master Templates

| File | Work Type | Key Standards Included |
| :--- | :--- | :--- |
| **[ISSUE_TEMPLATE/01-epic.yml](./ISSUE_TEMPLATE/01-epic.yml)** | **Epic** | Large multi-feature initiative; checks repository roadmap/status docs rather than forcing one filename. |
| **[ISSUE_TEMPLATE/02-feature.yml](./ISSUE_TEMPLATE/02-feature.yml)** | **Feature** | Distinct user-visible capability belonging to an Epic. |
| **[ISSUE_TEMPLATE/03-user-story.yml](./ISSUE_TEMPLATE/03-user-story.yml)** | **User Story** | User outcome (`As a... I want... So that...`) with full T-shirt estimate scale (`XS`, `S`, `M`, `L`, `XL`). |
| **[ISSUE_TEMPLATE/04-task.yml](./ISSUE_TEMPLATE/04-task.yml)** | **Task** | Concrete implementation, research, docs, or ops step with optional Subtask checkboxes. |
| **[ISSUE_TEMPLATE/05-bug.yml](./ISSUE_TEMPLATE/05-bug.yml)** | **Bug** | Separate defect work type with **Security & Privacy non-disclosure notice** and **Portfolio Risk mapping**. |
| **[ISSUE_TEMPLATE/config.yml](./ISSUE_TEMPLATE/config.yml)** | Config (Private Default) | Disables blank issues and links to `zakshub/project-os` for private repositories. |
| **[PULL_REQUEST_TEMPLATE.md](./PULL_REQUEST_TEMPLATE.md)** | Pull Request | Plain-English summary, linked issue, real test results, safety checks, and repo-native docs check. |

---

## 1. Selecting Templates for Public vs. Private Repositories

| Repository Visibility | `01–04` Templates & PR Template | `05-bug.yml` Adjustment | `config.yml` Contact Links |
| :--- | :--- | :--- | :--- |
| **Private repositories** (e.g., `Zak-Intelligence-OS-Architecture-Planning`, `project-os`) | Copy directly from `templates/github/`. | Copy directly from `templates/github/ISSUE_TEMPLATE/05-bug.yml`. | Copy `config.yml` directly (links to `zakshub/project-os`). |
| **Public repositories** (e.g., `voicecity`, `grow-prod`, `zirc-client`) | Copy directly from `templates/github/`. | Keep the security non-disclosure warning and link to that repo's public `SECURITY.md` or `docs/PRIVACY_SECURITY.md` if present. | **Do NOT link `config.yml` to the private `zakshub/project-os` URL** (public visitors get a 404). Point `contact_links` to the repo's own public `SECURITY.md` / `docs/PRIVACY_SECURITY.md` and `README.md`. |

### Public Repository `config.yml` Pattern
```yaml
blank_issues_enabled: false
contact_links:
  - name: Security & Privacy Policy (Read First)
    url: https://github.com/zakshub/<REPO_NAME>/blob/main/SECURITY.md
    about: Do NOT post exploitable security vulnerabilities or private personal data in public issues.
  - name: Project Documentation & Contributor Guide
    url: https://github.com/zakshub/<REPO_NAME>/blob/main/README.md
    about: Public documentation, development setup, and AGENTS.md rules for this repository.
```

---

## 2. How Bugs Are Assigned Portfolio Risk

The **Bugs and Risks** view on **Zakshub Portfolio** filters items using `-status:Done risk:Low,Medium,High,Critical`. A Bug with `Risk = None` will **not** appear in that view automatically.

When linking any Bug to **Zakshub Portfolio**, always map Severity/Priority to the `Risk` field:

| Bug Severity / Priority | Portfolio `Risk` Field |
| :--- | :--- |
| `P0-Critical` (crash, data loss, security leak, blocks release) | **`Critical`** |
| `P1-High` (major feature broken, no easy workaround) | **`High`** |
| `P2-Medium` (issue with workaround) | **`Medium`** |
| `P3-Low` (minor cosmetic or rare edge case) | **`Low`** |

---

## 3. Explaining Private Project OS Resources to Public Contributors

In public repositories (`README.md` and `AGENTS.md`), never force external contributors to click broken links to private repositories. Use clear wording such as:

> *Maintainers coordinate delivery standards and cross-project tracking via the private `zakshub/project-os` repository and central **Zakshub Portfolio** board. External contributors do not need access to private Project OS repositories—everything required to contribute is documented publicly inside this repository (`README.md`, `AGENTS.md`, `docs/`, and `.github/` templates).*

---

## 4. Respecting Each Repository's Own Roadmap & Status Documents

Do **not** create duplicate `PROJECT_STATUS.md` files if a repository already tracks progress in its own established documents (such as `docs/ROADMAP.md`, `docs/ACCEPTANCE_CHECKLIST.md`, `PROJECT_TRACKER.md`, or `STATUS.md`). The master Epic and PR templates intentionally refer to **"project documentation and roadmap/status records"** so each repository updates its own canonical files.

---

## How to Install in an Active Repository
Copy `ISSUE_TEMPLATE/` and `PULL_REQUEST_TEMPLATE.md` into the target repository's `.github/` directory via a short-lived Pull Request, adjusting `config.yml` for public visibility when applicable (see [procedures/project-onboarding.md](../../procedures/project-onboarding.md)).
