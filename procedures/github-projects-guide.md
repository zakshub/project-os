# Procedure: GitHub Projects Configuration Guide

> **Plain-English summary:** GitHub Projects is your single visual command center for all projects. This guide defines the exact board architecture, fields, statuses, views, work hierarchy, and **verified GitHub API capabilities & limitations** discovered during Phase 3.

---

## 1. Board Architecture (Avoid Board Sprawl)

| Board Tier | Purpose | Rule |
| :--- | :--- | :--- |
| **A. Central Portfolio Board (`Zakshub Portfolio`, Project #2)** | High-level view across **all active projects**, milestones, priority bugs, risks, and target releases. Link: https://github.com/users/zakshub/projects/2 (Private). | One central board only (reused from empty Project #2). |
| **B. Individual Product Boards** | Deep day-to-day execution board for a **substantial multi-milestone product** (e.g., `GROW`, `VoiceCity`, `Zak Intelligence OS`, `NEXUS`, `ZIRC`, `Production Studio`, `Mechwise`). | Create **only** when a single product has enough active Epics/Features/Tasks to justify its own board. Always check `gh project list --owner zakshub` first to avoid duplicates. |
| **C. Small / Experimental / Educational / Reference / Paused Repos** | Lightweight or inactive repos (`sha`, `nlab`, `multarc`, paused/legacy/empty repos). | **Never create dedicated boards for these.** Active light repos appear only on **Zakshub Portfolio**. |

> **Existing Board Safety Rule:**  
> Leave **Project #1** (`sibexp`, https://github.com/users/zakshub/projects/1) completely untouched. Never delete, rename, or overwrite an existing board without inspecting its contents and getting explicit owner approval.

---

## 2. Standard Work Hierarchy

```text
Project  ──▶  Phase  ──▶  Epic  ──▶  Feature  ──▶  User Story  ──▶  Task  ──▶  Subtask
```

- **Bug** is a **separate Work Type** (not buried inside a Feature or User Story).
- **Release** (`v0.1.0`, `v1.0.0`, `v1.1.0`, `M4`) is a **delivery version target**, NOT an Epic. Multiple Epics or Bug fixes can ship in one Release, and one large Epic can span multiple Releases.

---

## 3. Standard Board Fields (11 Core Fields — Verified Live on Project #2)

| # | Field Name | GitHub Field Type | Options / Purpose |
| :-: | :--- | :--- | :--- |
| 1 | **Status** | Single Select (built-in updated) | `Backlog` (Gray), `Ready` (Blue), `In Progress` (Yellow), `In Review` (Orange), `Testing` (Pink), `Blocked` (Red), `Done` (Green) |
| 2 | **Project** | Single Select | `Project OS`, `VoiceCity`, `GROW`, `ZIRC Client`, `Production Studio`, `SMAI`, `Zak Intelligence OS`, `NEXUS`, `STRAW`, `Creative Production Studio`, `Mechwise`, `Sabeen`, `SHA`, `NeuroLab`, `MULTARC` |
| 3 | **Phase** | Single Select | `01-Idea`, `02-Research`, `03-Definition`, `04-Requirements`, `05-Design`, `06-Architecture`, `07-DevPrep`, `08-Implementation`, `09-QA`, `10-Staging`, `11-Production`, `12-Monitoring`, `13-Maintenance` |
| 4 | **Work Type** | Single Select | `Epic`, `Feature`, `User Story`, `Task`, `Subtask`, `Bug`, `Research`, `Portfolio Item` |
| 5 | **Priority** | Single Select | `P0-Critical` (Red), `P1-High` (Orange), `P2-Medium` (Yellow), `P3-Low` (Gray) |
| 6 | **Assignees** | Built-in (`ASSIGNEES`) | Native GitHub user assignment supporting `assignee:@me` filtering (never create a duplicate custom text field named `Assignee`) |
| 7 | **Start Date** | Date | Planned or actual start date (drives the Roadmap timeline) |
| 8 | **Target Date** | Date | Target completion date (drives the Roadmap timeline and due sorting) |
| 9 | **Estimate** | Single Select | `XS` (<1h), `S` (2–4h), `M` (1–2d), `L` (3–5d), `XL` (>1w — consider splitting) |
| 10 | **Release** | Text | Free-form version target (e.g., `v0.1.0`, `v1.0.0`, `M4`) so patches never require editing dropdown options |
| 11 | **Risk** | Single Select | `None`, `Low`, `Medium`, `High`, `Critical` |

---

## 4. Standard Views (5 Distinct Views — Verified Live on Project #2)

| View # | View Name | Layout | Verified Filter | Visible Columns / Fields | Web UI Grouping & Sorting |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Portfolio Roadmap** | `ROADMAP_LAYOUT` | `-status:Done` | Timeline layout *(Roadmap rejects `visibleFieldIds` via API)* | Date fields: `Start Date` + `Target Date`; Group by `Project`; Sort by `Target Date (Asc)` |
| **2** | **Work Board** | `BOARD_LAYOUT` | *(All statuses shown)* | `Title`, `Assignees`, `Linked pull requests`, `Project`, `Phase`, `Work Type`, `Priority`, `Estimate`, `Release`, `Risk` | Columns auto-grouped by `Status` (`verticalGroupBy=['Status']` verified via API); optional Sort by `Priority (Asc)` |
| **3** | **My Work** | `TABLE_LAYOUT` | `assignee:@me -status:Done` | `Title`, `Status`, `Linked pull requests`, `Project`, `Phase`, `Work Type`, `Priority`, `Target Date`, `Estimate`, `Risk` | Group by `Status`; Sort by `Priority (Asc)` |
| **4** | **Bugs and Risks** | `TABLE_LAYOUT` | `-status:Done risk:Low,Medium,High,Critical` | `Title`, `Assignees`, `Status`, `Project`, `Work Type`, `Priority`, `Target Date`, `Release`, `Risk` | Group by `Risk`; Sort by `Priority (Asc)` *(Convention: assign every Bug at least `Low` risk)* |
| **5** | **Releases** | `TABLE_LAYOUT` | `has:release` | `Title`, `Status`, `Linked pull requests`, `Project`, `Phase`, `Work Type`, `Priority`, `Target Date`, `Release`, `Risk` | Group by `Release`; Sort by `Target Date (Asc)` |

---

## 5. Verified GitHub Projects V2 API Capabilities & Limitations (Phase 3 Findings)

These findings were verified directly against GitHub's live GraphQL schema (`__type` introspection) and REST API on **2026-11-27**:

### Fully Supported via GraphQL API & `gh` CLI
- Renaming boards and updating visibility, short description, and README (`updateProjectV2`).
- Updating built-in `Status` single-select options while preserving existing option IDs (`updateProjectV2Field`).
- Creating custom Single Select, Date, Text, Number, and Iteration fields (`createProjectV2Field`).
- Creating and updating Views (`createProjectV2View`, `updateProjectV2View`) including `name`, `layout` (`TABLE_LAYOUT`, `BOARD_LAYOUT`, `ROADMAP_LAYOUT`), `filter` query string, and ordered `configuration.visibleFieldIds` on Table and Board views.
- Automatic `Status` column grouping (`verticalGroupByFields`) when creating a `BOARD_LAYOUT` view.
- Adding issues/PRs (`gh project item-add`) and setting item field values (`updateProjectV2ItemFieldValue`).

### Verified GitHub API Limitations (Must Complete in Web UI When Setting Up New Boards)
1. **Grouping, Sorting & Roadmap Date-Axis Fields Are Read-Only in GraphQL:**  
   `ProjectV2ViewConfigurationInput` currently exposes **only `visibleFieldIds`**. While GraphQL queries can *read* `groupByFields` and `sortByFields`, GitHub does not yet expose write inputs to configure table grouping, sorting, or Roadmap `Start Date`/`Target Date` axis bindings programmatically. Additionally, REST `/users/{username}/projectsV2/{project_number}/views` returns `404 Not Found`.
   - **Action when creating any future board:** Configure all fields, views, layouts, filters, and visible columns via API first, then spend 1 minute in GitHub's Web UI selecting **Date fields**, **Group by**, and **Sort by** on each tab and clicking **Save**.
2. **Roadmap Layout Rejects `visibleFieldIds`:**  
   Passing `configuration.visibleFieldIds` on `ROADMAP_LAYOUT` returns HTTP error `Roadmap views do not support visible fields.` Omit `configuration` when creating or updating Roadmap views via GraphQL.
3. **No Cross-Field `OR` in Project View Filters:**  
   GitHub Projects supports comma-separated `OR` within the *same* field (e.g., `risk:Low,Medium,High,Critical`) and space-separated `AND`, but **cannot** express `OR` across two different fields (e.g., `work-type:Bug OR risk:High`).
   - **Project OS Convention:** Assign every `Bug` a `Risk` rating (`Low` for P3, `Medium` for P2, `High` for P1, `Critical` for P0), while normal low-risk features stay `None` or blank. Then `-status:Done risk:Low,Medium,High,Critical` cleanly surfaces **both** all open Bugs and all Risk-flagged items in one unified **Bugs and Risks** view.

---

## 6. CLI Authentication Verification

Before running any GitHub Projects command:
```bash
gh auth status
```
Confirm `'project'` appears in `Token scopes`. If missing inside the current execution environment, run `gh auth refresh -s project` directly in that environment and approve the one-time device code at `https://github.com/login/device`. Never copy `hosts.yml` or tokens across machines or users.
