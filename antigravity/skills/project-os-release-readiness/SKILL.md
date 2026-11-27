---
name: project-os-release-readiness
description: >-
  Run the Security & Privacy Checklist and the 18-point Production Readiness Checklist,
  verify Staging and rollback readiness, and prepare GitHub Release notes before any
  staging or production launch. Use this skill when preparing a release, tagging a
  version, or checking whether a product is safe to deploy.
---

# Project OS — Release & Production Readiness Gate

> **Hard Safety Rule:** Never execute a production deployment or irreversible database migration without Zak's explicit approval.

## Steps
1. **Confirm release baseline:**
   - Verify `main` is clean and all target PRs for the release are merged.
   - Verify GitHub Actions CI passes on the target `main` commit (`gh run list`).
   - Check `gh issue list --label bug` and confirm zero open `P0-Critical` or release-blocking `P1-High` bugs.
2. **Run Security & Privacy Audit:**
   - Walk through every applicable item in `checklists/security-and-privacy.md` (secrets scan, `.gitignore`, auth/permissions, input validation, dependency audit, privacy/offline boundaries).
3. **Run the 18-Point Production Readiness Checklist:**
   - Walk through all 18 items in `checklists/production-readiness.md`.
   - Mark each item `PASS`, `FAIL`, or `N/A (with a 1-line reason)` backed by concrete evidence—never assume pass.
4. **Verify Staging & Rollback Readiness:**
   - Confirm Staging (or clean local install for offline/desktop apps) passed smoke tests.
   - Confirm pre-deploy backup step (if stateful) and exact rollback tag/command are documented (`procedures/deployment-and-rollback.md`).
5. **Draft plain-English Release Notes & Approval Request:**
   - Summarize Added, Changed, Fixed, and Security items in simple English.
   - State any remaining risks, expected operating costs, and exact verification commands run.
   - Request Zak's explicit approval before publishing the tag/release or deploying to Production.

## Verification
- After Zak approves and release is tagged (`gh release create vX.Y.Z --target main`), confirm `gh release view vX.Y.Z` succeeds and post-deployment smoke tests pass cleanly.
