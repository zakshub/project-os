# Procedure: Release Management

> **Plain-English summary:** A **Release** is an official, tested milestone of your product (like `v1.0.0`) tagged permanently on GitHub. Releases let you know exactly what shipped, explain changes in plain English, and roll back cleanly if needed.

> **Important Distinction:**  
> A **Release is NOT an Epic.** An Epic groups related work around a goal; a Release is a numbered snapshot of `main` delivered at a point in time.

---

## 1. Semantic Versioning (`vMAJOR.MINOR.PATCH`)

| Version Format | When to Increment | Plain-English Example |
| :--- | :--- | :--- |
| **`v0.x.y`** *(Pre-1.0)* | Early active development before first stable production launch | `v0.1.0` (first working local prototype), `v0.2.0` (new capability) |
| **`v1.0.0`** *(Major)* | First production-ready release—or later breaking changes (`v2.0.0`) | First public launch or major redesign changing user data/APIs |
| **`v1.1.0`** *(Minor)* | New backward-compatible features added cleanly | Adding Urdu export or a new dashboard tab |
| **`v1.1.1`** *(Patch)* | Bug fixes or security patches only (no new features) | Fixing a crash on empty audio input |

---

## 2. Step-by-Step Release Checklist

1. **Confirm `main` is clean and green:**
   - All target PRs for the release are merged into `main`.
   - All GitHub Actions CI checks pass on the latest `main` commit.
   - No `P0-Critical` or release-blocking `Bug` issues remain open for this version.
2. **Update version metadata & `CHANGELOG.md` (if present):**
   - Bump version in `pyproject.toml`, `package.json`, `VERSION`, or Gradle config via a small PR (`chore/prepare-v1.0.0`).
   - Summarize changes in simple English under **Added**, **Changed**, **Fixed**, and **Security**.
3. **Complete Pre-Release Gates:**
   - For pre-1.0 internal milestones: confirm Stage 09 automated + manual QA passed.
   - For production launches (`v1.0.0+`): confirm Stage 10 Staging + [checklists/production-readiness.md](../checklists/production-readiness.md) passed and **Zak explicitly approved the release**.
4. **Create the Git Tag & GitHub Release from `main`:**
   ```bash
   gh release create v1.0.0 --target main --title "v1.0.0 — Plain-English Milestone Title" --notes-file release-notes.md
   ```
   *(Never force-move an already published release tag. If a mistake is found after tagging, publish `v1.0.1` instead.)*
5. **Update Tracking:**
   - Move completed release issues to `Done` on **Zakshub Portfolio** (and product board if applicable).
   - Update `PROJECT_STATUS.md` with the published release version and date.
