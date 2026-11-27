# Procedure: New Project Creation

> **Plain-English summary:** Use this recipe whenever a fresh idea is approved to become a real repository. It prevents creating empty junk repos or skipping validation.

---

## Before Creating a Repository

1. **Check for duplicates first:** Search [portfolio/repository-inventory.md](../portfolio/repository-inventory.md) and `gh repo list zakshub`. Do not create a second repo for an existing product unless an explicit separation decision (like `grow` vs `grow-prod`) is recorded.
2. **Complete Stage 01 (Idea Capture):** Confirm the problem, target user, and constraints are written down.
3. **Decide visibility:**
   - **Private** by default for personal tools, unpublished commercial products, client work, or anything touching private data/strategy.
   - **Public** only when intentionally open-source or public-facing.
4. **Pick a clean repository name:** Short, lowercase, hyphenated (`kebab-case`), memorable, and matching the product name.

---

## Step-by-Step Creation Checklist

1. **Create the GitHub repository** with `main` as the default branch (never `master`, `dev`, or `staging`):
   ```bash
   gh repo create zakshub/<repo-name> --private --description "<one-line plain-English purpose>" --clone
   ```
   *(Use `--public` only if intentionally public.)*
2. **Add baseline starter files** tailored to the project tier (`Small`, `Medium`, or `Large` from [lifecycle/README.md](../lifecycle/README.md)):
   - `README.md` (from [templates/docs/README-template.md](../templates/docs/README-template.md)) — includes a link back to `zakshub/project-os`.
   - `AGENTS.md` (from [antigravity/AGENTS-template.md](../antigravity/AGENTS-template.md)) — project-specific rules + reading order.
   - `.gitignore` matching the language/runtime (always ignoring `.env`, secrets, build outputs, and caches).
   - `docs/PRODUCT_BRIEF.md` (from [templates/docs/PRODUCT_BRIEF.md](../templates/docs/PRODUCT_BRIEF.md)).
   - `docs/PROJECT_STATUS.md` (from [templates/docs/PROJECT_STATUS.md](../templates/docs/PROJECT_STATUS.md)).
   - `.github/ISSUE_TEMPLATE/` and `.github/PULL_REQUEST_TEMPLATE.md` (from [templates/github/](../templates/github/README.md)) once work tracking starts.
3. **Do NOT force irrelevant boilerplate:** If the project is still in Stage 02 research (no application code yet), wait until Stage 07 before adding language-specific CI workflows or deployment configs.
4. **Register in the Portfolio:**
   - Add the new repository to [portfolio/repository-inventory.md](../portfolio/repository-inventory.md).
   - Add an entry to **Zakshub Portfolio** (`https://github.com/users/zakshub/projects/2`) with `Project`, `Phase = 01-Idea` (or `02-Research`), `Status = Backlog`, and `Priority`.
   - Do **not** create a separate individual product board yet—wait until Stage 07 confirms multi-milestone scope.
5. **Enable branch protection on `main`** once the repository is ready for active code PRs (see [standards/git-and-release-management.md](../standards/git-and-release-management.md)).

---

## Verification
- Confirm `main` exists on GitHub with a clean initial commit.
- Confirm `README.md` links to `zakshub/project-os` and explains the project in plain English.
- Confirm the project appears in **Zakshub Portfolio** and `portfolio/repository-inventory.md`.
