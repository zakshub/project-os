# Stages 05–06: UX & UI Design and Technical Architecture

> **Plain-English summary:** Design how the product looks and feels for humans, and design how the software works underneath—before writing full production code.

---

## Stage 05: UX & UI Design

> **Mandatory Intelligence Integration:**  
> Whenever a project has a user interface, consult **`zakshub/designer`** (`/root/.intelligence/designer`) before making UX/UI decisions. Whenever photographic assets, artwork, or custom imagery are required, consult **`zakshub/studio`** (`/root/.intelligence/studio`) under the **Designer–Studio Contract**. If a project has no visual UI (e.g., a pure CLI or backend API), keep Stage 05 focused strictly on CLI/API ergonomics and skip unnecessary visual deliverables.

- **Purpose:** Design clear, intuitive, accessible screens, navigation, interaction states, and visual assets grounded in verified design intelligence rather than generic templates.
- **Required Activities:**
  1. Inspect `/root/.intelligence/designer` (`SENTINEL.md`, `constitution/designer-studio-contract.md`, `brain/architecture.md`, `brain/brand-intelligence/`, `pilots/wcag-labels/`).
  2. Define information architecture, screen inventory, navigation flow, and responsive layout behavior (mobile + desktop where applicable).
  3. Define interaction states for every key screen: empty state, loading state, success state, error state, and disabled/permission-gated state.
  4. Verify accessibility fundamentals (contrast, clear labels, keyboard navigation, readable typography, RTL support for Urdu when applicable).
  5. If visual/photographic assets are needed, prepare a Designer brief (`id`, `intent`, `audience`, `placement`, `composition`, `accessibility`, `acceptance_criteria`) and execute visual production through `/root/.intelligence/studio` with both `image_qc` (Studio) and `design_fit_qc` (Designer) passing.
  6. Optional: Create interactive wireframes or prototypes in **Figma** (only for substantial UI products where visual review before coding saves rework).
- **Expected Deliverables:**
  - *Small projects:* Concise `docs/UX_DIRECTION.md` (screen list, layout rules, key states).
  - *Medium/Large projects:* `docs/UX_SPEC.md` or design system spec + wireframes/prototypes + verified visual assets (with QC notes if imagery was created).
- **Responsible Role:** Antigravity applying `zakshub/designer` (and `zakshub/studio` for imagery); Product Owner (Zak) reviews and approves visual direction.
- **GitHub Work Items:**
  - `Epic`: `EPIC: Stage 05 — UX & UI Design`
  - `Tasks` for information architecture, design system/wireframes, accessibility review, and asset creation (`Phase = 05-Design`).
- **Completion Criteria:**
  - Every V1 user journey from Stage 04 has a clear interface plan including empty/loading/error states.
  - Accessibility requirements and Designer–Studio QC (where imagery applies) are verified.
- **Required Approvals:** **Zak Design Approval** before building UI screens in Stage 08.

---

## Stage 06: Technical Architecture

- **Purpose:** Choose a reliable, maintainable, cost-appropriate technical blueprint—covering components, data storage, APIs, security boundaries, third-party services, and deployment model—before coding begins.
- **Required Activities:**
  1. Select the simplest proven technology stack that fits the requirements (avoid over-engineering).
  2. Design the system components, data model/database schema, API contracts, and integration boundaries.
  3. Define security and privacy controls: authentication, authorization, secrets handling, input validation, data isolation, and offline/local boundaries where required.
  4. Estimate operating costs (confirm free-tier or budget ceiling) and define backup & recovery expectations.
  5. Record major irreversible or high-impact choices as **ADRs** (`docs/decisions/ADR-XXXX-...md`).
- **Expected Deliverables:**
  - `docs/ARCHITECTURE.md` (using [templates/docs/ARCHITECTURE.md](../templates/docs/ARCHITECTURE.md)).
  - `docs/SECURITY.md` (or threat model section for High-Risk projects).
  - Key Architecture Decision Records (`docs/decisions/`).
  - Updated `docs/RISK_REGISTER.md` with technical risks.
- **Responsible Role:** Antigravity proposes architecture and trade-offs in simple English; Product Owner (Zak) approves major choices and cost/privacy implications.
- **GitHub Work Items:**
  - `Epic`: `EPIC: Stage 06 — Technical Architecture`
  - `Tasks` for architecture spec, data model, security review, and ADRs (`Phase = 06-Architecture`).
- **Completion Criteria:**
  - Architecture aligns with all V1 requirements and constraints (cost, privacy, platform).
  - Database/storage plan, auth/security model, and hosting target are clearly documented.
  - All major technology decisions have recorded rationale (ADRs).
- **Required Approvals:** **Zak Architecture & Cost Approval** before starting Stage 07 (Development Preparation).
