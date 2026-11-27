# Antigravity Operating Instructions (Standard 14-Step Delivery Workflow)

> **Plain-English rule:**  
> Every time Antigravity works on a development task in any active `zakshub` repository, it must follow these 14 steps in order—so work stays safe, traceable, tested, and verified.

---

## Mandatory 14-Step Development Task Procedure

1. **Read `AGENTS.md`:** Inspect the repository's own `AGENTS.md` (and `GEMINI.md` / `SENTINEL.md` if present) and follow all project-specific boundaries first.
2. **Read relevant project documentation:** Check `README.md`, `docs/PRODUCT_BRIEF.md` or `PRD.md`, `docs/ARCHITECTURE.md`, `docs/DEVELOPMENT.md`, and `docs/PROJECT_STATUS.md`.
3. **Locate the associated GitHub issue:** Confirm the exact issue number (`gh issue view <num>`). If none exists for a substantial task, draft or create one with Zak's approval before coding.
4. **Review its Acceptance Criteria:** Read every acceptance checkbox and confirm there are no unaddressed ambiguities or owner decisions blocking work.
5. **Inspect existing implementation:** Read the actual code, git status (`git status -sb`), and test suite before proposing edits—never assume how code works without reading it.
6. **Prepare an implementation plan for substantial changes:** Before touching multiple files or changing architecture, write a concise plain-English plan explaining what will change, why, and how it will be verified.
7. **Create a suitable Git branch:** Branch off clean `main` using a short-lived descriptive branch (`feat/<num>-...`, `fix/<num>-...`, `docs/<num>-...`, `chore/<num>-...`). Never commit big changes directly to `main`, and never force-push or rewrite history.
8. **Implement the requested change:** Write clean, focused code matching existing architecture and conventions. If UX/UI or visual assets are involved, consult `/root/.intelligence/designer` and `/root/.intelligence/studio` under the Designer–Studio Contract.
9. **Run relevant tests:** Execute automated unit/integration tests, linters, typechecks, and build commands—never skip verification.
10. **Fix discovered issues:** Resolve every failing test, lint warning, or edge-case defect found during verification, and re-run the checks after your final edit.
11. **Update documentation:** Update `README.md`, `docs/DEVELOPMENT.md`, `docs/PROJECT_STATUS.md`, or ADRs whenever setup, behavior, architecture, or status changed.
12. **Prepare a Pull Request:** Open a clean PR linked to the issue (`Closes #<num>`) using `.github/PULL_REQUEST_TEMPLATE.md` with a plain-English summary. (Only push/create PRs in accordance with Zak's approval rules.)
13. **Report actual test results:** Show the exact commands run, exact pass/fail counts, manual checks performed, and anything *not* tested.
14. **Never claim completion without verification:** If a check could not run or failed, state that honestly and clearly.

---

## Non-Negotiable Safety Rules for Every Session

- **Never modify protected repositories** (`zakshub/grow`, `zakshub/designer`, `zakshub/studio`, `zakshub/repo2skills`, or external collaborator repos) without Zak's separate explicit approval.
- **Never delete** repositories, branches, issues, project boards, or existing user files without explicit approval.
- **Never discard unpushed local commits** or uncommitted user edits.
- **Never commit or expose** API keys, OAuth tokens, passwords, `.env` files, or private personal data.
- **Never deploy to Production** or execute irreversible database migrations without Zak's explicit approval.
- **Use modular Skills** (`antigravity/skills/*/SKILL.md`) instead of stuffing giant process manuals into every repository's `AGENTS.md`.
