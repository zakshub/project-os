# Issue Creation Standards & Work Hierarchy

> **Plain-English summary:** A clear GitHub Issue prevents misunderstandings and rework. Before any non-trivial work begins, there should be an Issue stating *what* is needed, *why* it matters, and *how we prove it is done*.

---

## 1. Standard Work Hierarchy

```text
Project
 └── Phase (Lifecycle Stages 01–13)
      └── Epic (Large multi-week goal or milestone)
           └── Feature (User-facing capability)
                └── User Story (One specific user need & outcome)
                     └── Task (Concrete technical/design/doc step)
                          └── Subtask (Small checklist item inside a Task)
```

### Critical Rules
1. **A `Bug` is a separate Work Type with a required Portfolio `Risk` value:** Never hide a broken behavior inside a `Feature` or `Task`. Always open a `Bug` issue using `05-bug.yml` and set its Portfolio `Risk` field (`P3-Low → Low`, `P2-Medium → Medium`, `P1-High → High`, `P0-Critical → Critical`) so it appears automatically in the **Bugs and Risks** view.
2. **A `Release` is NOT an `Epic`:** `v1.0.0` is a **Release** (a milestone of shipped software tracked in the `Release` field and GitHub Releases). `EPIC: Voice Cloning Reference Pipeline` is an **Epic**.
3. **Right-size the hierarchy & estimates:** Use the standard T-shirt sizes (`XS`, `S`, `M`, `L`, `XL` — consider splitting `XL` stories). Small repositories do not need all 6 layers for a tiny 20-minute fix—a standalone `Task` or `Bug` issue is completely fine!
4. **Update each repository's own roadmap/status docs:** At `Done`, update that repo's established roadmap/status records (`docs/ROADMAP.md`, `docs/ACCEPTANCE_CHECKLIST.md`, `PROJECT_STATUS.md`, or `PROJECT_TRACKER.md`) rather than creating duplicate status files.

---

## 2. Title Naming Convention

Start titles with a clear prefix so any board or list is instantly readable:

| Work Type | Title Prefix | Good Example |
| :--- | :--- | :--- |
| **Epic** | `EPIC:` | `EPIC: Milestone 4 — Transparent Recommendation Engine` |
| **Feature** | `FEATURE:` | `FEATURE: WAV Audio Import & Acoustic Quality Inspector` |
| **User Story** | `STORY:` | `STORY: As a user, I can upload a WAV file and see SNR quality feedback` |
| **Task** | `TASK:` | `TASK: Implement deterministic career candidate scoring rules` |
| **Bug** | `BUG:` | `BUG: App crashes when reference transcript is empty` |

---

## 3. Definition of Ready (Before Starting Implementation)
An Issue should only move from `Backlog` → `Ready` when:
- Its goal is understandable in plain English.
- **Acceptance Criteria** (concrete, testable checkboxes) are written down.
- Parent `Epic` / `Feature` link is included (for structured products).
- Any blocking dependency or owner decision is resolved.

## 4. Definition of Done (Before Moving to `Done`)
An Issue may move to `Done` **only** when:
- Every Acceptance Criterion is checked off with real evidence.
- Code changes are merged into `main` via a reviewed Pull Request (not left unmerged on a branch).
- Automated tests and linters ran and passed (actual results reported).
- Relevant documentation (`README.md`, `DEVELOPMENT.md`, `PROJECT_STATUS.md`) was updated.

---

## 5. Standard Labels (Optional Lightweight Set)
Keep labels consistent and minimal across active repositories:
- Work types: `epic`, `feature`, `story`, `task`, `bug`, `research`
- Priority: `priority:critical`, `priority:high`, `priority:medium`, `priority:low`
- Status helper: `blocked`, `needs-approval`, `security`
