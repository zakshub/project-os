# Git Branching, Pull Requests & Release Standards

> **Plain-English summary:** Keep `main` always clean and working. Do all new work on temporary branches, review changes through Pull Requests, and mark versions using GitHub Releases—never permanent `MVP` or `V1` branches.

---

## 1. Branching Rules

1. **`main` is the single stable branch.** It must always build and pass tests.
2. **Short-lived feature branches for all changes.** Branch off the latest `main`, finish one scoped issue, open a Pull Request, merge, and delete the temporary branch.
3. **Never create long-lived version branches** such as `MVP`, `V1`, `V2`, `Enterprise`, or permanent `dev` branches.
   - *Why?* Long-lived parallel branches drift apart, cause painful merge conflicts, and make it unclear which branch is the real product. Use **Git tags and GitHub Releases** (`v0.1.0`, `v1.0.0`) for version milestones instead.
4. **Never rewrite existing Git history.** Force-pushing to `main` (`git push --force`) and rebasing shared/published history are strictly forbidden.
5. **Legacy repositories with non-`main` default branches:** Do not blindly rename `master`, `staging`, or `dfe` on paused/legacy repos without checking deployment scripts and getting Zak's approval first.

### Branch Naming Convention
```text
<type>/<issue-number>-<short-kebab-description>
```
Examples:
- `feat/12-wav-quality-check` — New feature or story
- `fix/18-empty-transcript-crash` — Bug fix
- `docs/22-update-architecture` — Documentation only
- `chore/25-onboard-project-os` — Repo setup, CI, dependencies, maintenance
- `test/30-add-scoring-regression` — Tests only

---

## 2. Commit Message Guidelines
Write clear, descriptive commit messages using Conventional Commit prefixes:
- `feat:` new capability
- `fix:` bug fix
- `docs:` documentation change
- `test:` test addition or fix
- `chore:` tooling, CI, templates, dependencies
- `refactor:` code structure cleanup without behavior change

Example: `fix(audio): return validation error on empty WAV upload (#18)`

---

## 3. Pull Request Standards
- Keep Pull Requests **small and focused** on one issue or logical slice.
- Always fill out `.github/PULL_REQUEST_TEMPLATE.md`, including:
  - Plain-English summary of *what* changed and *why*.
  - Linked Issue (`Closes #12`).
  - Exact verification commands run and real test results.
  - Risks or follow-up items.
- Prefer **Squash and Merge** (or Merge Commit when preserving clean milestone commits) once CI checks pass and review is complete.

---

## 4. Branch Protection on `main` (Where Practical & Supported)

> **GitHub Plan Note:** On GitHub Free accounts, branch protection rules / rulesets work cleanly on **Public repositories**. For **Private repositories** on GitHub Free, GitHub restricts server-side branch protection rules to Pro/Team plans; in those private repos, enforce the same discipline via `AGENTS.md`, Pull Requests, and CI workflows.

Where supported on `main`, enable:
- Require a Pull Request before merging.
- Require status checks (CI workflow) to pass before merging.
- Disallow force pushes (`--force`) and branch deletion on `main`.

---

## 5. Git Tags & GitHub Releases
Use Semantic Versioning tags (`v0.1.0`, `v1.0.0`, `v1.0.1`) created from verified commits on `main` and published as GitHub Releases. Full workflow: [procedures/release-management.md](../procedures/release-management.md).
