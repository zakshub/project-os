# Procedure: Project Onboarding into Project OS

> **Plain-English summary:** Once an existing or new repository is confirmed as **Active**, follow these safe steps to plug it into your Project Operating System without breaking code or overwriting existing docs.

---

## Preconditions
- [procedures/existing-project-assessment.md](./existing-project-assessment.md) has been completed (for existing repos).
- Repository is confirmed **Active** and **not** on the Protected list (unless explicitly authorized).
- Application source code will **not** be altered just to apply project management standards.

---

## Onboarding Steps (Always Use a Feature Branch + PR)

1. **Create a short-lived branch** from `main` (e.g., `chore/onboard-project-os`). Never force-push or rewrite Git history.
2. **Add or carefully update `AGENTS.md`:**
   - If `AGENTS.md` (or `GEMINI.md` / `ANTIGRAVITY.md`) already exists, **preserve all existing project-specific rules** and append a concise Project OS reference section linking to `zakshub/project-os`.
   - If missing, create `AGENTS.md` from [antigravity/AGENTS-template.md](../antigravity/AGENTS-template.md) tailored to this repo's real folders, stack, and test commands.
3. **Link to Project OS in `README.md` (with public vs. private awareness):**
   - Review the existing `README.md` first. Add a concise "Project Operating System" / contributor section without erasing existing content.
   - **Private repos:** Link directly to `zakshub/project-os` and `Zakshub Portfolio`.
   - **Public repos:** Explain that maintainers use the private `zakshub/project-os` governance repo and `Zakshub Portfolio`, while public contributors only need the public docs, `AGENTS.md`, and `.github/` templates inside this repository (avoid exposing dead private links as mandatory contributor steps).
4. **Use each repository's own roadmap and status documents:**
   - Do **not** duplicate docs that already exist under different names (such as `docs/ROADMAP.md`, `docs/ACCEPTANCE_CHECKLIST.md`, `PROJECT_TRACKER.md`, or `STATUS.md`). Update the repo's existing canonical status/roadmap files instead.
   - Only add missing docs that genuinely match the repo's size/tier (e.g., `docs/DEVELOPMENT.md`, `docs/PROJECT_STATUS.md`, or `docs/SECURITY.md`).
5. **Add tailored GitHub Issue & Pull Request templates (public vs. private selection):**
   - Copy canonical forms from [templates/github/](../templates/github/README.md) into `.github/ISSUE_TEMPLATE/` and `.github/PULL_REQUEST_TEMPLATE.md`.
   - **Public repos:** Replace `config.yml` contact links with public links inside the repository (`SECURITY.md` or `docs/PRIVACY_SECURITY.md` + `README.md`), and keep the public non-disclosure security warning in `05-bug.yml`.
   - **Private repos:** Use the default `config.yml` linking to `zakshub/project-os`.
   - Confirm `05-bug.yml` includes the **Portfolio Risk** mapping (`P3→Low`, `P2→Medium`, `P1→High`, `P0→Critical`) so linked bugs automatically appear in **Bugs and Risks**.
   - Skip software bug/PR forms for pure non-software creative repos (like `multarc`).
   - If templates already exist, review and harmonize rather than blindly overwriting.
6. **Add or verify GitHub Actions CI (only where code & runnable tests/builds exist):**
   - Inspect existing workflows first—never duplicate working CI.
   - For active code repos without CI, add a lightweight, fast CI workflow that runs verified lint/test/build commands on PRs and pushes to `main`.
7. **Verify before opening the Pull Request:**
   - Run existing tests locally to confirm zero regressions.
   - Validate any added YAML files parse cleanly.
   - Open a Pull Request summarizing every added/updated file in plain English.
8. **Connect to GitHub Projects:**
   - Record or update the project's status in **Zakshub Portfolio** (`https://github.com/users/zakshub/projects/2`).
   - Connect relevant open issues (such as `grow-prod` `#1–#6`) to the appropriate GitHub Project board.
   - Update [portfolio/repository-inventory.md](../portfolio/repository-inventory.md).

---

## Verification Checklist
- [ ] Existing source code and Git history completely untouched.
- [ ] Existing documentation preserved and reviewed before editing.
- [ ] `AGENTS.md` present and accurate for this repo's actual commands.
- [ ] Link to `zakshub/project-os` added.
- [ ] Appropriate Issue & PR templates installed (for code/product repos).
- [ ] CI check passes on the onboarding Pull Request.
- [ ] Repo recorded on **Zakshub Portfolio**.
