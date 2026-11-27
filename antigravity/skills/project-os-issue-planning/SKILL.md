---
name: project-os-issue-planning
description: >-
  Decompose a product brief, PRD, milestone, or bug list into properly structured
  GitHub Issues (Epic, Feature, User Story, Task, Subtask, and separate Bug items)
  and link them cleanly to GitHub Projects without duplicating boards or confusing
  Releases with Epics. Use this skill when planning milestones or creating issues.
---

# Project OS — Issue Planning & Board Linking

Use this skill when turning product scope, roadmaps, or discovered defects into structured GitHub Issues and Project items.

## Rules to Enforce
1. **Work hierarchy:** `Project → Phase → Epic → Feature → User Story → Task → Subtask`.
2. **Bugs are separate:** Always create defects as `BUG:` issues (`Work Type = Bug`), never hidden inside feature tasks.
3. **Releases are NOT Epics:** Track target versions (`v0.1.0`, `v1.0.0`, `M4`) in the `Release` field and GitHub Releases—never as an Epic title.
4. **Right-size work:** Small projects can use concise `TASK:` / `BUG:` issues directly without unnecessary layers.
5. **Check existing boards first:** Always run `gh project list --owner zakshub` before creating or linking anything so boards are never duplicated.

## Steps
1. Read the project's `PRODUCT_BRIEF.md` / `PRD.md` / `ROADMAP.md` and check existing issues (`gh issue list --state all`).
2. Group work by Lifecycle Phase (`01-Idea` through `13-Maintenance`) and target Release.
3. Draft each issue with:
   - Clear title prefix (`EPIC:`, `FEATURE:`, `STORY:`, `TASK:`, or `BUG:`).
   - Plain-English goal understandable to a non-developer.
   - Explicit parent link (e.g., `Parent: #1`).
   - Testable Acceptance Criteria checkboxes.
4. Present the drafted issue plan to Zak before bulk-creating issues (or proceed directly if Zak already approved the milestone).
5. Create approved issues using `gh issue create` and link them to **Zakshub Portfolio** (`gh project item-add 2 --owner zakshub --url <issue-url>`) and the product's individual board (if one exists).
6. Set Project fields accurately (`Status`, `Project`, `Phase`, `Work Type`, `Priority`, `Release`, `Risk`, dates/estimate).

## Verification
- Run `gh issue list -R zakshub/<repo>` to confirm all issues exist with clean titles and no duplicates.
- Run `gh project item-list <num> --owner zakshub` to verify items appear on the intended board with populated fields.
