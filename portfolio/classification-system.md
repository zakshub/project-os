# Repository Classification System

> **Plain-English rule:**  
> Apply the right amount of structure to each repository—never force heavy boards or CI pipelines onto empty placeholders, old tutorials, or non-software creative writing folders.

---

## Classification Categories

| Class | Meaning | Project OS Infrastructure Applied | GitHub Project Board? |
| :--- | :--- | :--- | :--- |
| **Active Substantial Product** | Actively developed software product with meaningful architecture, multiple milestones, or real users. | Full standard: `AGENTS.md`, tailored project docs, Issue & PR templates, CI workflow where code exists, link to `project-os`, Releases. | **Zakshub Portfolio** + Individual Product Board (only when multi-milestone tracking justifies it) |
| **Active Early / Client / Creative** | Actively worked on, but either still in Stage 01–02 feasibility, a single client site, or a non-software creative project. | Light, tailored adoption only (e.g., `AGENTS.md`, `README.md`, lightweight templates if useful; never add fake software CI to non-code repos). | **Zakshub Portfolio** only (no separate board) |
| **Canonical Intelligence / Reference** | Shared knowledge brains (`designer`, `studio`, `repo2skills`), frozen baselines (`grow`), superseded references (`zos`, `zis`), or environment configs (`pixelcoding`). | **Protected or read-mostly.** Never modify protected canonical repos without explicit owner approval. | Optional reference entry on **Zakshub Portfolio** (no separate board) |
| **Paused** | Substantial product or prototype with no active sprint right now. May be resumed later. | **Leave untouched** while paused. Do not auto-promote or add boilerplate until Zak explicitly reactivates it. | Optional `Paused` record on **Zakshub Portfolio** (no separate board) |
| **Experimental / Prototype** | Short-lived technical test, spike, or legacy early prototype. | Leave untouched unless promoted to Active. | **None** |
| **Educational / Practice** | Courses, coding challenges, tutorials, or 1–2 commit stubs. | Leave untouched (candidate for GitHub Archive if Zak chooses). | **None** |
| **Empty Reserved Namespace** | 0 commits, 0 KB placeholder repository created to reserve a name. | Leave completely untouched until an idea enters Stage 01–07. | **None** |
| **Archived** | Completed, superseded, or retired repository locked read-only on GitHub. | Follow [procedures/project-completion-and-archival.md](../procedures/project-completion-and-archival.md). | **None** |
| **Out of Scope (External / Legacy Org)** | Repositories owned by other developers (collaborator access) or legacy org practice repos. | **Strictly never modify external collaborator repositories.** | **None** |

---

## Rules for Changing a Repository's Classification

1. **Never promote a Paused repository automatically.** Only Zak can promote a `Paused` repo back to `Active`.
2. **Respect Protected Repositories at all times:** `zakshub/grow`, `zakshub/designer`, `zakshub/studio`, `zakshub/repo2skills`, and external collaborator repos require explicit separate approval before any edit.
3. **Document overlaps before merging:** When two repositories appear related (for example, `prodstud` and `creative-production-studio`), keep them separate until their differences are documented in an ADR and Zak approves any consolidation.
4. **Update both places:** Whenever a repository changes class, update `portfolio/repository-inventory.md` and its item on **Zakshub Portfolio**.
