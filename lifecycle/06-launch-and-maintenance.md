# Stages 12–13: Launch & Monitoring and Maintenance & Evolution

> **Plain-English summary:** Shipping Version 1 is the beginning of real-world operation. Watch closely right after launch, keep software healthy and secure over time, and plan future releases—or archive cleanly when a project finishes its mission.

---

## Stage 12: Launch & Monitoring

- **Purpose:** Observe real-world behavior during the first days and weeks after launch so errors, downtime, performance issues, cost spikes, or user confusion are caught early.
- **Required Activities:**
  1. Verify uptime monitoring, error logging/alerting, and basic usage analytics (only the tools justified for the project—see [tools/tool-integration-register.md](../tools/tool-integration-register.md)).
  2. Check operating costs and free-tier quotas (hosting, database, AI API usage) during the first 24 hours, 7 days, and 30 days.
  3. Collect real user feedback and triage incoming issues into `Bug` vs. future `Feature` requests.
  4. Confirm automated backups are actually running and restorable.
- **Expected Deliverables:**
  - Post-launch verification note (24h / 7-day health check in `PROJECT_STATUS.md` or portfolio status update).
  - Triaged GitHub Issues for any bugs or immediate usability improvements.
- **Responsible Role:** Product Owner (Zak) reviews user feedback and cost metrics; Antigravity assists with log/health checks and issue triage.
- **GitHub Work Items:**
  - Post-launch monitoring `Task` (`Phase = 12-Monitoring`) + any newly filed `Bug` or `Feature` issues.
- **Completion Criteria:**
  - No unresolved launch-critical errors or outages.
  - Monitoring, backups, and cost alerts are confirmed active (where applicable to the product type).
- **Required Approvals:** **Zak Post-Launch Sign-Off** transitioning the product into steady-state Stage 13 (Maintenance & Evolution).

---

## Stage 13: Maintenance & Evolution

- **Purpose:** Keep the live product reliable, secure, and useful over its lifetime—shipping planned `v1.1`, `v1.2`, or `v2.0` releases, or pausing/archiving the project cleanly when it is no longer needed.
- **Required Activities:**
  1. Review security alerts and dependency updates (e.g., Dependabot PRs) on a regular cadence (see [procedures/monitoring-and-maintenance.md](../procedures/monitoring-and-maintenance.md)).
  2. Triage and fix production bugs via short-lived `fix/` branches and patch releases (`v1.0.1`).
  3. Periodically test backup restoration and review operating costs.
  4. Plan future enhancements cleanly by cycling new initiatives back through Stages 01–11 as scoped Releases (`v1.1.0`, `v2.0.0`)—never creating long-lived `V2` or `Enterprise` branches.
  5. When a product is paused or completed, execute [procedures/project-completion-and-archival.md](../procedures/project-completion-and-archival.md) so knowledge is preserved cleanly.
- **Expected Deliverables:**
  - Patch and minor GitHub Releases (`v1.0.x`, `v1.x.0`) with clear changelogs.
  - Periodic plain-English status reports (`procedures/status-reporting.md`).
  - Updated classification in `portfolio/repository-inventory.md` if the project transitions to Paused or Archived.
- **Responsible Role:** Product Owner (Zak) sets maintenance/release priorities; Antigravity implements approved fixes, dependency updates, and new release features.
- **GitHub Work Items:**
  - Maintenance `Tasks`, `Bugs`, and next-release `Epics` tagged with target `Release` (`Phase = 13-Maintenance`).
- **Completion Criteria:**
  - Ongoing stage; completed only when the project is formally handed off, superseded, or archived under `procedures/project-completion-and-archival.md`.
- **Required Approvals:** Zak approves each minor/major release, dependency breaking change, or decision to pause/archive the repository.
