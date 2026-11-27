# Decision Records & Risk Management Standards

> **Plain-English summary:** Big choices should be written down so you remember *why* you made them, and big risks should be spotted early while they are still cheap to fix.

---

## Part 1: Architecture & Project Decision Records (ADRs)

### When to Write an ADR
Write a short 1-page ADR (using [templates/docs/ADR-template.md](../templates/docs/ADR-template.md)) whenever a decision is **hard to reverse** or affects **cost, security, data, or product boundaries**, such as:
- Choosing a database, backend framework, AI model provider, or hosting platform.
- Setting strict offline, privacy, or zero-budget boundaries.
- Deciding whether two related repositories remain separate or consolidate.
- Changing authentication, licensing, or data retention models.

### ADR Lifecycle
- `Proposed` → `Accepted` → (optionally later) `Superseded by ADR-XXXX` or `Deprecated`.
- Store inside `docs/decisions/ADR-XXXX-short-title.md`.
- Never silently delete an old decision—record the new decision and link them so history stays traceable.

---

## Part 2: Risk Management

### Risk Rating Matrix

| Risk Level | When to Assign | Required Action |
| :--- | :--- | :--- |
| **`Critical`** | Could expose secrets/private data, corrupt user data, violate legal/safety rules, or incur uncontrolled costs | **Stop and mitigate immediately.** Requires Zak's direct sign-off before proceeding. |
| **`High`** | Could block a release, break core functionality, or fail an external dependency/quota | Must have an active mitigation plan tracked in `docs/RISK_REGISTER.md` and visible in **Zakshub Portfolio → Bugs and Risks**. |
| **`Medium`** | Could slow delivery or cause rework if ignored | Document mitigation and review at each milestone gate. |
| **`Low`** | Minor inconvenience with easy fallback | Note in risk register and monitor passively. |

### Where Risks Live
- **Portfolio-wide risks:** [docs/RISK_REGISTER.md](../docs/RISK_REGISTER.md) + `Risk` field on **Zakshub Portfolio**.
- **Product-specific risks:** Each Medium/Large repository's `docs/RISK_REGISTER.md` (created from [templates/docs/RISK_REGISTER.md](../templates/docs/RISK_REGISTER.md)).
