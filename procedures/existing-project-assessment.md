# Procedure: Existing Project Assessment

> **Plain-English summary:** Always inspect an existing repository thoroughly *before* touching a single file. This prevents accidental overwrites, duplicate boards, or breaking working software.

---

## Step 1: Check Protection & Ownership Rules First
1. Check whether the repository is owned by `zakshub` (never modify external collaborator repos).
2. Check if it is on the **Protected List** (`grow`, `designer`, `studio`, `repo2skills`) in [portfolio/repository-inventory.md](../portfolio/repository-inventory.md). If protected, **stop** unless Zak explicitly authorizes edits.
3. If a local clone exists, run `git status -sb` and `git log --branches --not --remotes` to check for uncommitted changes or unpushed commits (e.g., `straw`). **Never discard or overwrite local work.**

## Step 2: Inspect Repository Evidence (Read-Only)
Collect verified facts across these 10 dimensions:
1. **Purpose:** Read `README.md`, `PRODUCT_BRIEF.md`, or `docs/` to verify what the product actually is.
2. **Implementation status:** Inspect source folders (`src/`, `app/`, `tests/`), recent commits, and `PROJECT_STATUS.md` (if present).
3. **Documentation inventory:** List root `.md` files, `docs/`, and existing agent instructions (`AGENTS.md`, `GEMINI.md`, `SENTINEL.md`, `ANTIGRAVITY.md`).
4. **Tech stack & runtime:** Check `package.json`, `pyproject.toml`, `go.mod`, `build.gradle.kts`, `Dockerfile`, `.env.example`.
5. **Branching health:** Check default branch (`main` vs legacy `master`/`staging`/`dfe`) and list open/stale branches.
6. **Issues & Pull Requests:** Run `gh issue list --state open` and `gh pr list --state open`.
7. **Releases & tags:** Run `gh release list` and `git tag`.
8. **CI / Automation:** Inspect `.github/workflows/`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `dependabot.yml`.
9. **Existing GitHub Projects:** Check linked projects via `gh project list --owner zakshub` so boards are never duplicated.
10. **Tests:** Identify how tests run locally (do not assume tests pass until actually executed).

## Step 3: Classify Honestly
Assign one category from [portfolio/classification-system.md](../portfolio/classification-system.md):
- `Active Substantial Product`
- `Active Early / Client / Creative`
- `Canonical Intelligence / Reference`
- `Paused`
- `Experimental / Prototype`
- `Educational / Practice`
- `Empty Reserved Namespace`
- `Archived`

## Step 4: Produce a Gap & Recommendation Summary
Before modifying the repo, present Zak with a short plain-English summary listing:
- Verified purpose, current lifecycle stage, and classification.
- Existing strengths to preserve (existing docs, tests, workflows, open PRs).
- Missing Project OS items that genuinely help *this* repository.
- Items intentionally skipped because they would add noise.
- Approval request before running [procedures/project-onboarding.md](./project-onboarding.md).
