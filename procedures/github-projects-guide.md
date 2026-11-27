# Procedure: GitHub Projects Configuration Guide

> **Plain-English summary:** GitHub Projects is your single visual command center for all projects. This guide defines the exact board architecture, fields, statuses, views, and work hierarchy so every project stays consistent without clutter.

---

## 1. Board Architecture (Avoid Board Sprawl)

| Board Tier | Purpose | Rule |
| :--- | :--- | :--- |
| **A. Central Portfolio Board (`Zakshub Portfolio`, Project #2)** | High-level view across **all active projects**, milestones, priority bugs, risks, and target releases. | One central board only (reused from empty Project #2). |
| **B. Individual Product Boards** | Deep day-to-day execution board for a **substantial multi-milestone product** (e.g., `GROW`, `VoiceCity`, `Zak Intelligence OS`, `NEXUS`, `ZIRC`, `Production Studio`, `Mechwise`). | Create **only** when a single product has enough active Epics/Features/Tasks to justify its own board. Always check `gh project list --owner zakshub` first to avoid duplicates. |
| **C. Small / Experimental / Educational / Reference / Paused Repos** | Lightweight or inactive repos (`sha`, `nlab`, `multarc`, paused/legacy/empty repos). | **Never create dedicated boards for these.** Active light repos appear only on **Zakshub Portfolio**. |

> **Existing Board Safety Rule:**  
> Leave **Project #1** (`sibexp`) untouched. Never delete, rename, or overwrite an existing board without inspecting its contents and getting explicit owner approval.

---

## 2. Standard Work Hierarchy

```text
Project  ──▶  Phase  ──▶  Epic  ──▶  Feature  ──▶  User Story  ──▶  Task  ──▶  Subtask
```

- **Bug** is a **separate Work Type** (not buried inside a Feature or User Story).
- **Release** (`v0.1.0`, `v1.0.0`, `v1.1.0`) is a **delivery version target**, NOT an Epic. Multiple Epics or Bug fixes can ship in one Release, and one big Epic can span multiple Releases.

---

## 3. Standard Board Fields (11 Core Fields)

| # | Field Name | GitHub Field Type | Options / Purpose |
| :-: | :--- | :--- | :--- |
| 1 | **Status** | Single Select (built-in) | `Backlog`, `Ready`, `In Progress`, `In Review`, `Testing`, `Blocked`, `Done` |
| 2 | **Project** | Single Select | Product name (e.g., `Project OS`, `VoiceCity`, `GROW`, `ZIRC Client`, `Production Studio`, `SMAI`, `Zak Intelligence OS`, `NEXUS`, `STRAW`, `Creative Production Studio`, `Mechwise`, `Sabeen`, `SHA`, `NeuroLab`, `MULTARC`) |
| 3 | **Phase** | Single Select | `01-Idea`, `02-Research`, `03-Definition`, `04-Requirements`, `05-Design`, `06-Architecture`, `07-DevPrep`, `08-Implementation`, `09-QA`, `10-Staging`, `11-Production`, `12-Monitoring`, `13-Maintenance` |
| 4 | **Work Type** | Single Select | `Epic`, `Feature`, `User Story`, `Task`, `Subtask`, `Bug`, `Research`, `Portfolio Item` |
| 5 | **Priority** | Single Select | `P0-Critical`, `P1-High`, `P2-Medium`, `P3-Low` |
| 6 | **Assignee** | Built-in (`Assignees`) | Person responsible (`zakshub`) |
| 7 | **Start Date** | Date | Planned or actual start date (drives Roadmap timeline) |
| 8 | **Target Date** | Date | Target completion date (drives Roadmap timeline) |
| 9 | **Estimate** | Single Select (or Number) | T-shirt size (`XS`, `S`, `M`, `L`, `XL`) or story points for quick effort clarity |
| 10 | **Release** | Text (or Single Select) | Target version tag (e.g., `v0.1.0`, `v1.0.0`, `M4`) |
| 11 | **Risk** | Single Select | `None`, `Low`, `Medium`, `High`, `Critical` |

---

## 4. Standard Views (5 Views)

| View Name | Layout | Grouping / Filtering | Purpose (Plain English) |
| :--- | :--- | :--- | :--- |
| **Portfolio Roadmap** | Roadmap (Timeline) | Dates: `Start Date` → `Target Date`, grouped by `Project` | Visual calendar showing what is happening across all active products and when. |
| **Work Board** | Board (Kanban) | Columns by `Status` (`Backlog` → `Done`) | Day-to-day board showing work moving left-to-right to completion. |
| **My Work** | Table (or Board) | Filter: `assignee:@me -status:Done` | Quick personal focus list of what needs your attention right now. |
| **Bugs and Risks** | Table | Filter: `work-type:Bug` OR `risk:Medium,High,Critical` | Dedicated safety view so defects and high-risk items never hide. |
| **Releases** | Table | Grouped by `Release` | Shows exactly which features and bug fixes are included in each upcoming version. |

> **API & Web UI Note:**  
> GitHub CLI (`gh project`) and GitHub GraphQL API fully support creating/editing boards, custom fields, single-select options, repository links, and items. Where GitHub's GraphQL API limits creating or configuring saved *view* filters/layouts programmatically, verify exact API support first and document any single-click Web UI step honestly—never claim a view exists unless verified via API or UI!

---

## 5. CLI Authentication Verification

Before running any GitHub Projects command:
```bash
gh auth status
```
Confirm `'project'` appears in `Token scopes`. If missing, run `gh auth refresh -s project` inside the active execution environment and approve the one-time device code at `https://github.com/login/device`.
