# ADR-0001: Adopt a GitHub-Native Project Operating System

- **Status:** Accepted
- **Date:** 2026-11-27
- **Decider:** Zak (`zakshub`)

---

## Context (The Problem)

Across 67 repositories under `zakshub`, product planning previously lived in scattered Markdown files, with almost no GitHub Issues (only 1 repository), almost no Issue/PR templates (only 2 repositories), zero formal GitHub Releases, and no central portfolio view. Maintaining separate third-party project tools (such as Jira, Notion, Trello, or Slack) would add subscription costs, duplicate data entry, and disconnect planning from actual code and AI coding sessions.

## Decision

1. Establish **`zakshub/project-os`** (Private) as the single canonical repository for lifecycle procedures, engineering standards, templates, checklists, tool registers, and modular Antigravity Skills.
2. Use **GitHub Projects V2** as the central tracking platform:
   - Reuse existing empty Project #2 renamed to **`Zakshub Portfolio`** as the central portfolio board.
   - Leave existing Project #1 (`sibexp`) untouched.
   - Create individual product boards **only** for substantial multi-milestone products where detailed tracking is justified.
3. Keep all work tracking inside GitHub Issues, Pull Requests, GitHub Actions, and GitHub Releases rather than adopting external PM tools.

## Alternatives Considered

| Option | Why Not Chosen |
| :--- | :--- |
| **Jira / Linear + Notion** | Extra monthly cost, separate logins, and requires manual syncing between tickets and GitHub PRs/code. |
| **Markdown-only tracking per repo** | Cannot show cross-project priorities, roadmap dates, bugs, or releases across all active products in one view. |
| **One giant `AGENTS.md` copied into every repo** | Quickly drifts out of sync across dozens of repositories and wastes AI context window tokens. Modular skills + concise repo `AGENTS.md` linking back to `project-os` is cleaner and easier to maintain. |

## Consequences

- **Positive:** Zero extra software cost; tight integration between Issues, Branches, PRs, CI, Releases, and Antigravity CLI; consistent workflow across every active repository.
- **Trade-offs / Risks:** GitHub Projects V2 requires the `project` CLI OAuth scope in every environment that automates board updates; custom view creation/filtering in Projects V2 has some API limits that must be verified and documented honestly.
- **Review Trigger:** Revisit only if a future multi-person team requires capabilities GitHub Projects cannot support (such as complex external client ticketing).
