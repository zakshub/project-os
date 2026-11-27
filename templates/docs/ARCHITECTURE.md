# Technical Architecture — <Project Name>

- **Owner:** Zak (`zakshub`)
- **Last Updated:** YYYY-MM-DD
- **Lifecycle Stage:** Stage 06 (Technical Architecture)

---

## 1. High-Level Overview (Plain English)
Explain in 1 short paragraph how the major pieces of this application fit together.

```text
[User / Browser / Device] ──▶ [Frontend / CLI] ──▶ [Backend / Core Engine] ──▶ [Storage / Database]
```

## 2. Technology Stack

| Layer | Technology Choice | Why Chosen (Plain English) |
| :--- | :--- | :--- |
| **Frontend / UI** | | |
| **Backend / Engine** | | |
| **Storage / Database** | | |
| **Testing & CI** | | |
| **Hosting / Packaging** | | |

## 3. Core Modules & Directory Structure
- `src/` or `app/`:
- `tests/`:
- `docs/`:

## 4. Data Model & Storage
- Key entities/tables and where data is stored.
- Backup & migration approach.

## 5. Security, Privacy & Trust Boundaries
- Authentication / authorization model (if applicable).
- Secrets management (`.env` locally, host/GitHub Secrets in deployment).
- Outbound network calls (or explicit offline-only guarantee).

## 6. Cost & Operational Limits
- Expected monthly cost:
- Free-tier quotas or API spend caps:

## 7. Related Decisions (ADRs)
- [ADR-0001](./decisions/ADR-0001-example.md)
