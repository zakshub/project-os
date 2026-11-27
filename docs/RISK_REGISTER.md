# Central Project OS Risk Register

> **Why this file exists:**  
> Tracking known risks openly prevents surprises. Each risk records what could go wrong, how likely and severe it is, and what concrete rule keeps us safe.

**Last Updated:** 2026-11-27  
**Owner:** Zak (`zakshub`)

---

## Active Portfolio & System Risks

| ID | Risk Description (Plain English) | Likelihood | Impact | Mitigation / Control | Status |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **OS-R1** | **Process bloat across small or paused repos:** Adding heavy templates, CI, or project boards to 60+ repos would create noise and maintenance overhead. | Medium | Medium | Enforce strict classification (`portfolio/classification-system.md`): only Active Substantial Products receive full onboarding; paused, experimental, educational, and empty repos stay untouched. | Mitigated |
| **OS-R2** | **Unintentional edits to protected canonical repos or local unpushed work:** Modifying `grow`, `designer`, `studio`, `repo2skills`, external collaborator repos, or overwriting unpushed commits (such as the 2 local commits in `straw`) could break authoritative work. | Low | High | Explicit Protected Repository list in `AGENTS.md`, `portfolio/repository-inventory.md`, and `project-os-repo-audit` skill; always run `git status` and require owner approval before touching protected repos. | Mitigated |
| **OS-R3** | **Overlapping product repositories causing split effort:** Several families overlap (`Zak-Intelligence-OS-Architecture-Planning` vs `zos`/`zis`; `prodstud` vs `creative-production-studio`). | Medium | Medium | Keep `Zak-Intelligence-OS-Architecture-Planning` Active and `zos`/`zis` as Reference; keep `prodstud` and `creative-production-studio` separate until an explicit comparison document / ADR resolves their boundaries. | Monitoring |
| **OS-R4** | **GitHub CLI authentication environment mismatch:** Linux Mint (`zak`) and Antigravity's PRoot-Distro environment (`root`) hold separate `gh` tokens. | Low | Medium | Documented OAuth device-flow refresh procedure (`gh auth refresh -s <scope>`). Never copy tokens across environments; verify with `gh auth status` before board operations. | Mitigated |
| **OS-R5** | **Unreviewed stale PRs and non-`main` default branches:** 12 open PRs (including 5 Dependabot PRs in `medibot`) and 6 repos using `master`/`staging`/`dfe` default branches exist from before `project-os`. | Medium | Low | Track open PRs transparently in the repository inventory; never blindly rename branches or auto-merge stale PRs without per-repo review. | Open |
| **OS-R6** | **Zero GitHub Releases published so far:** Active products do not yet tag formal releases, making rollbacks harder once live. | High | Medium | Standardize SemVer tags + GitHub Releases in `procedures/release-management.md` and track targets in the `Release` field on **Zakshub Portfolio**. | Open |

---

## How to Update This Register
- Review during monthly portfolio check-ins or whenever a new high-risk project enters Stage 06 (Technical Architecture) or Stage 10 (Staging Deployment).
- Project-specific risks belong inside each repository's own `docs/RISK_REGISTER.md` (created from [templates/docs/RISK_REGISTER.md](../templates/docs/RISK_REGISTER.md)).
