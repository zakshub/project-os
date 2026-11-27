# Stages 01–02: Idea Capture, Research & Problem Validation

> **Plain-English summary:** Before building anything, capture the idea clearly and verify whether the problem is real, worth solving, and technically possible within your budget and constraints.

---

## Stage 01: Idea Capture

- **Purpose:** Record a raw idea cleanly in one place without committing to building it yet.
- **Required Activities:**
  1. Write down the problem being solved, who faces it, and why existing options fall short.
  2. Note any non-negotiable constraints (offline runtime, \$0 budget, privacy, Urdu/English support, target device).
  3. Check `portfolio/repository-inventory.md` to confirm whether an existing repository already covers this domain—avoid creating duplicate repos.
- **Expected Deliverables:**
  - Short Idea Note or initial `docs/PRODUCT_BRIEF.md` (Section 1–2) — or a draft item in **Zakshub Portfolio** under `Backlog`.
  - *Small projects:* 10-line summary in a portfolio item is enough.
  - *Medium/Large projects:* 1-page `PRODUCT_BRIEF.md`.
- **Responsible Role:** Product Owner (Zak), optionally assisted by Antigravity for structuring notes.
- **GitHub Work Items:** One **Portfolio Draft Item** (or an `Epic` issue in an existing repo) with `Phase = 01-Idea` and `Status = Backlog`.
- **Completion Criteria:**
  - Problem statement, target user, and primary constraint are written in plain English.
  - Confirmed no accidental overlap with an existing active repository.
- **Required Approvals:** Zak decides whether the idea advances to Stage 02 (Research) or stays parked in `Backlog`.

---

## Stage 02: Research & Problem Validation

- **Purpose:** Gather real evidence that the problem matters, understand alternatives/competitors, and check technical, legal, and cost feasibility before designing or coding.
- **Required Activities:**
  1. Research target users, workflows, competitors, or domain rules (using verified primary sources—never guesses).
  2. Check licensing, privacy, regulatory, or API cost constraints (e.g., AI model licenses, WhatsApp rules, free-tier quotas, offline hardware limits).
  3. Run a small, time-boxed technical feasibility check if the core technology is unproven (e.g., testing a voice model or connectome dataset first).
  4. Document key risks and open questions.
- **Expected Deliverables:**
  - `docs/DISCOVERY_REPORT.md` or `docs/TECHNICAL_FEASIBILITY.md` (for Medium/Large projects) or a validation section inside `PRODUCT_BRIEF.md` (for Small projects).
  - Initial risk entries in `docs/RISK_REGISTER.md` (for Medium/Large projects).
  - Explicit **Go / Pivot / Pause** recommendation with evidence.
- **Responsible Role:** Antigravity (research & feasibility analysis) + Product Owner (Zak) for domain judgment.
- **GitHub Work Items:**
  - `Epic`: `EPIC: Stage 02 — Research & Feasibility Validation`
  - `Tasks`: Research tasks (competitor review, licensing check, feasibility spike) with `Phase = 02-Research`.
- **Completion Criteria:**
  - Evidence sources are cited and verified (no fabricated numbers or unverified assumptions).
  - Technical feasibility, cost boundaries, and major risks are explicitly documented.
  - Clear Go / Pivot / Pause recommendation is ready.
- **Required Approvals:** **Zak Go/No-Go Approval** before proceeding to Stage 03 (Product Definition).
