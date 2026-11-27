# Stages 03–04: Product Definition, Requirements & User Journeys

> **Plain-English summary:** Turn a validated idea into a crystal-clear picture of what Version 1 will (and will **not**) do, and map every step a user takes from start to finish.

---

## Stage 03: Product Definition

- **Purpose:** Lock the product vision, target audience, strict Version 1 (MVP) boundary, out-of-scope list, and measurable success criteria so scope creep does not stall delivery.
- **Required Activities:**
  1. Define the target user persona(s) and core value proposition.
  2. Separate **Must-Have (V1)** capabilities from **Later (V2+)** and **Explicitly Out of Scope**.
  3. Define 3–5 concrete success metrics (how you will know V1 actually works and helps users).
  4. Decide repository classification (`Active`, `Early`, etc.) and whether the project needs its own GitHub Project board later.
- **Expected Deliverables:**
  - Completed `docs/PRODUCT_BRIEF.md` (using [templates/docs/PRODUCT_BRIEF.md](../templates/docs/PRODUCT_BRIEF.md)).
  - High-level `docs/ROADMAP.md` showing Release V1 vs. future milestones (using [templates/docs/ROADMAP.md](../templates/docs/ROADMAP.md)).
- **Responsible Role:** Product Owner (Zak) decides scope; Antigravity drafts and structures documents.
- **GitHub Work Items:**
  - `Epic`: `EPIC: Stage 03 — Product Definition`
  - Portfolio item updated to `Phase = 03-Definition`.
- **Completion Criteria:**
  - Clear In-Scope vs. Out-of-Scope table exists.
  - Target user, primary outcome, and V1 success criteria are unambiguous.
- **Required Approvals:** **Zak Scope Approval** locking the V1 boundary.

---

## Stage 04: Requirements & User Journeys

- **Purpose:** Translate the Product Definition into concrete functional requirements, non-functional requirements (speed, offline use, privacy, accessibility), and step-by-step user journeys that designers and developers can build against without guessing.
- **Required Activities:**
  1. Map the primary end-to-end user journeys (happy path + key failure/error states, such as offline mode, invalid input, or missing permissions).
  2. Write testable functional requirements and user stories (`As a [user], I want [action], so that [benefit]`) with explicit **Acceptance Criteria**.
  3. Specify non-functional requirements: privacy rules, data retention, supported devices/browsers, languages (e.g., Urdu RTL + English), performance budgets, and cost caps.
  4. Identify any external integrations or human-in-the-loop review gates.
- **Expected Deliverables:**
  - *Small projects:* User journeys and acceptance checklist added to `docs/PRODUCT_BRIEF.md`.
  - *Medium/Large projects:* `docs/PRD.md` (using [templates/docs/PRD.md](../templates/docs/PRD.md)) covering functional requirements, non-functional requirements, user journeys, and edge cases.
- **Responsible Role:** Antigravity drafts requirements & journeys; Product Owner (Zak) reviews and approves accuracy.
- **GitHub Work Items:**
  - `Epic`: `EPIC: Stage 04 — Requirements & User Journeys`
  - Draft `Feature` and `User Story` issues for V1 core journeys (`Phase = 04-Requirements`).
- **Completion Criteria:**
  - Every V1 feature has written, testable Acceptance Criteria.
  - Error states, privacy boundaries, and supported platforms are explicitly defined.
  - No major ambiguous "TBD" blocks remain in V1 core flows.
- **Required Approvals:** **Zak Requirements Sign-Off** before starting Stage 05 (UX & UI Design) and Stage 06 (Technical Architecture).
