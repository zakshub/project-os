# Reusable Antigravity Skills (`antigravity/skills/`)

> **Why modular skills exist (in simple English):**  
> Antigravity uses **progressive disclosure**—it reads only the short name and description of each skill until you actually need it. Splitting project management workflows into 5 small, focused skills saves memory, keeps instructions sharp, and works cleanly across every repository.

## Skill Catalog

| Skill Name | Folder | When Antigravity Activates It |
| :--- | :--- | :--- |
| **`project-os-delivery`** | [project-os-delivery/SKILL.md](./project-os-delivery/SKILL.md) | Implementing any feature, story, task, or bug fix through the 14-step delivery workflow. |
| **`project-os-issue-planning`** | [project-os-issue-planning/SKILL.md](./project-os-issue-planning/SKILL.md) | Breaking an idea, PRD, or milestone into structured GitHub Issues (`Epic → Feature → Story → Task → Subtask` + `Bug`) and linking them to GitHub Projects. |
| **`project-os-repo-audit`** | [project-os-repo-audit/SKILL.md](./project-os-repo-audit/SKILL.md) | Inspecting and classifying an existing repository safely before proposing any changes or onboarding. |
| **`project-os-release-readiness`** | [project-os-release-readiness/SKILL.md](./project-os-release-readiness/SKILL.md) | Auditing security, privacy, and the 18-point Production Readiness Checklist before Staging/Production release. |
| **`project-os-status-report`** | [project-os-status-report/SKILL.md](./project-os-status-report/SKILL.md) | Producing honest, plain-English weekly, milestone, or phase status reports and syncing portfolio state. |

## How Future Sessions Discover These Skills
- **Inside `zakshub/project-os` (Workspace Discovery):** Automatically enabled via [`.agents/skills.json`](../../.agents/skills.json), which registers `antigravity/skills`.
- **Across ALL Repositories (Global Discovery):** Register the local path to `antigravity/skills` inside `~/.gemini/config/skills.json` so every Antigravity session on this machine automatically discovers all 5 Project OS skills on demand without copying them into every repository:

```json
{
  "entries": [
    {
      "path": "/root/.gemini/antigravity-cli/scratch/project-os/antigravity/skills"
    }
  ]
}
```
