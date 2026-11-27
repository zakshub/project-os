# Standard 13-Stage Product Lifecycle (`lifecycle/`)

> **Why this folder exists (in simple English):**  
> Building software smoothly means doing things in the right order—so you do not write thousands of lines of code before checking whether the idea works, what users need, or how to keep data safe. Every project under `zakshub` follows these 13 stages, scaled up or down based on project size and risk.

---

## Complete Stage Roadmap

| Stage | Name | Guide | Primary Goal (Plain English) |
| :---: | :--- | :--- | :--- |
| **01** | **Idea Capture** | [01-idea-and-validation.md](./01-idea-and-validation.md) | Write down the idea clearly before forgetting it. |
| **02** | **Research & Problem Validation** | [01-idea-and-validation.md](./01-idea-and-validation.md) | Prove the problem is real and technically feasible before investing heavily. |
| **03** | **Product Definition** | [02-product-and-requirements.md](./02-product-and-requirements.md) | Decide exactly what Version 1 includes, excludes, and how success is measured. |
| **04** | **Requirements & User Journeys** | [02-product-and-requirements.md](./02-product-and-requirements.md) | Map step-by-step how real users interact with the product and write clear requirements. |
| **05** | **UX & UI Design** | [03-design-and-architecture.md](./03-design-and-architecture.md) | Design clean, accessible interfaces using `zakshub/designer` (and `zakshub/studio` for visuals). |
| **06** | **Technical Architecture** | [03-design-and-architecture.md](./03-design-and-architecture.md) | Choose tech stack, data model, security boundaries, and hosting plan—and record key ADRs. |
| **07** | **Development Preparation** | [04-preparation-and-implementation.md](./04-preparation-and-implementation.md) | Set up repo, templates, CI checks, local setup guide, and break work into GitHub Issues. |
| **08** | **Implementation** | [04-preparation-and-implementation.md](./04-preparation-and-implementation.md) | Build features incrementally on short-lived feature branches merged via Pull Requests. |
| **09** | **Testing & QA** | [05-testing-and-deployment.md](./05-testing-and-deployment.md) | Verify functionality, edge cases, UI responsiveness, accessibility, and security with real evidence. |
| **10** | **Staging Deployment** | [05-testing-and-deployment.md](./05-testing-and-deployment.md) | Deploy to a private rehearsal environment and run full pre-launch checks. |
| **11** | **Production Deployment** | [05-testing-and-deployment.md](./05-testing-and-deployment.md) | Release to real users after explicit owner approval, tagging a formal GitHub Release. |
| **12** | **Launch & Monitoring** | [06-launch-and-maintenance.md](./06-launch-and-maintenance.md) | Watch uptime, errors, performance, costs, and early user feedback right after launch. |
| **13** | **Maintenance & Evolution** | [06-launch-and-maintenance.md](./06-launch-and-maintenance.md) | Fix bugs, patch dependencies, run backups, plan v1.1/v2.0 releases, or archive cleanly. |

---

## Adapting Documentation Depth to Project Size & Risk

Never drown a small website or personal script in enterprise paperwork—and never launch a high-risk financial, medical, or industrial product on a sticky note.

| Project Tier | Examples | Required Documentation & Gates |
| :--- | :--- | :--- |
| **Small / Low-Risk** *(Client site, utility, early experiment)* | `sha`, `nlab` (early), `pixelcoding` | `README.md`, `AGENTS.md`, lightweight `PRODUCT_BRIEF.md` (1 page), basic Issue/PR templates, basic test/build check. Stages 01–04 can live inside one brief; Stages 10–12 can be lightweight preview + smoke check. Track on **Zakshub Portfolio** only. |
| **Medium / Standard Product** *(Single-user or focused software app)* | `voicecity`, `zirc-client`, `smai`, `straw`, `sabeen`, `nexus`, `prodstud` | Full `README.md`, `AGENTS.md`, `PRODUCT_BRIEF.md` or `PRD.md`, `ARCHITECTURE.md`, `ROADMAP.md`, `DEVELOPMENT.md`, `SECURITY.md`, `PROJECT_STATUS.md`, ADRs for big choices, CI workflow, Issue/PR templates, full Staging + Production Readiness Checklist before public launch. |
| **Large / High-Risk Product** *(Multi-user, financial, health, industrial safety, commercial)* | `grow-prod`, `mechwise`, `Zak-Intelligence-OS-Architecture-Planning`, `creative-production-studio`, `finbae`, `taxbot`, `medibot` | All Medium deliverables **plus** formal `RISK_REGISTER.md`, explicit threat model / privacy policy, strict automated test coverage, dedicated Individual GitHub Project board, staging verification sign-off, backup & rollback drill, and mandatory human approval at every stage gate. |

---

## Responsible Roles Across the Lifecycle

Since Zak leads projects solo alongside AI agents (Antigravity and specialized skills):

- **Product Owner (Zak):** Owns vision, scope, priorities, budget, security boundaries, and all stage approvals.
- **Engineering & Research Agent (Antigravity):** Researches, drafts plans/specs, writes code, configures CI, runs tests, prepares Pull Requests, and reports verified results.
- **Design Intelligence (`zakshub/designer`) & Visual Production (`zakshub/studio`):** Consulted during Stage 05 whenever UI design or photographic/artwork assets are required.
- **External Specialist / Reviewer (Optional):** Domain expert (e.g., engineer, clinician, lawyer) consulted on high-risk domain accuracy when needed.
