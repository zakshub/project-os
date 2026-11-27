# GitHub Issue & Pull Request Templates (`templates/github/`)

> **Why this folder exists (in simple English):**  
> When you click **New Issue** or open a **Pull Request** on GitHub, these templates automatically show clean fill-in-the-blank forms so nothing important (like Acceptance Criteria, reproduction steps, or test evidence) gets forgotten.

## Included Templates

| File | Work Type | When to Use |
| :--- | :--- | :--- |
| **[ISSUE_TEMPLATE/01-epic.yml](./ISSUE_TEMPLATE/01-epic.yml)** | **Epic** | Large multi-feature initiative or lifecycle stage milestone. |
| **[ISSUE_TEMPLATE/02-feature.yml](./ISSUE_TEMPLATE/02-feature.yml)** | **Feature** | Distinct user-visible capability belonging to an Epic. |
| **[ISSUE_TEMPLATE/03-user-story.yml](./ISSUE_TEMPLATE/03-user-story.yml)** | **User Story** | One specific user need and measurable outcome (`As a... I want... So that...`). |
| **[ISSUE_TEMPLATE/04-task.yml](./ISSUE_TEMPLATE/04-task.yml)** | **Task** | Concrete implementation, research, docs, or ops step (with optional Subtask checkboxes). |
| **[ISSUE_TEMPLATE/05-bug.yml](./ISSUE_TEMPLATE/05-bug.yml)** | **Bug** | Separate work type for anything broken, crashing, or violating Acceptance Criteria. |
| **[ISSUE_TEMPLATE/config.yml](./ISSUE_TEMPLATE/config.yml)** | Config | Keeps issue creation structured (disables blank issues and links to standards). |
| **[PULL_REQUEST_TEMPLATE.md](./PULL_REQUEST_TEMPLATE.md)** | Pull Request | Standard checklist requiring plain-English summary, linked issue, real test results, and safety verification. |

## How to Install in an Active Repository
Copy `ISSUE_TEMPLATE/` and `PULL_REQUEST_TEMPLATE.md` into the target repository's `.github/` directory via a short-lived Pull Request (see [procedures/project-onboarding.md](../../procedures/project-onboarding.md)).
