# Testing and Quality Assurance Standards

> **Plain-English summary:** Code is never "done" just because it looks right. Every change must be verified with real tests, real outputs, and honest reporting of anything that could not be tested.

---

## 1. The Iron Rule of Verification
**Never claim tests pass, builds succeed, or features work unless you actually executed the check after your final edit and observed it succeed.** If a test could not run (e.g., missing external API quota or hardware GPU), report that exact limitation honestly.

---

## 2. Testing Pyramid (Right-Sized per Project)

| Test Layer | What It Checks | Required For |
| :--- | :--- | :--- |
| **Static / Lint / Type Checks** | Syntax errors, broken imports, YAML/JSON validity, TypeScript types, link integrity | All active repositories (including docs-only repos via link/YAML checks) |
| **Unit Tests** | Individual functions, scoring rules, parsers, data validation, edge cases | All active software products |
| **Integration Tests** | Database reads/writes, API endpoints, file I/O, module interactions | Medium & Large products |
| **End-to-End / Smoke Tests** | Full user journeys from input to output (e.g., browser UI or CLI workflow) | Before every Staging & Production Release |
| **Manual & Visual QA** | Real human click-through, responsive mobile/desktop layout, Urdu RTL rendering, accessibility | Every UI change & pre-release gate |

---

## 3. Bug Severity & Triage Standard

Every discovered defect gets its own **`Bug` issue** (`05-bug.yml`) with a clear Priority:

| Priority | Meaning (Plain English) | Action Rule |
| :--- | :--- | :--- |
| **`P0-Critical`** | Security leak, data loss, crash on startup, or broken core flow | **Blocks release.** Fix immediately (or roll back if already live). |
| **`P1-High`** | Major feature broken with no easy workaround | **Blocks production launch.** Fix in current milestone. |
| **`P2-Medium`** | Noticeable issue with an acceptable workaround | Schedule in current or next minor release. |
| **`P3-Low`** | Minor cosmetic polish or rare edge case | Keep in `Backlog` until convenient. |

---

## 4. Regression Prevention Rule
Whenever a `P0` or `P1` bug is fixed, add an automated regression test that fails *before* the fix and passes *after* the fix—so the same bug can never silently return later.

---

## 5. Honest Test Reporting Format
Every Pull Request and phase completion report must state:
1. Exact commands run (e.g., `pytest`, `npm test`, `go test ./...`, `python3 scripts/validate_repo.py`).
2. Exact pass/fail/skipped counts.
3. Any manual checks performed.
4. Any areas **not** tested (and why).
