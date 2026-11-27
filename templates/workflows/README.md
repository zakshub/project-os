# Reusable GitHub Actions Starter Workflows (`templates/workflows/`)

> **Why this folder exists (in simple English):**  
> GitHub Actions is an automated safety inspector that runs on every Pull Request and push to `main`. Instead of writing CI files from scratch for every repository, copy the starter workflow below that matches the project's technology stack.

---

## Starter Workflow Catalog

| Starter File | Best For | What It Checks Automatically |
| :--- | :--- | :--- |
| **[python-ci.yml](./python-ci.yml)** | Python apps & services (`pyproject.toml` or `requirements.txt`) — e.g., `voicecity`, `smai`, `sabeen`, Python backend repos | Installs dependencies, checks Python syntax (`compileall`), runs `ruff` lint (if installed), and runs `pytest` (or `unittest` fallback). |
| **[node-ts-ci.yml](./node-ts-ci.yml)** | Node.js, JavaScript, TypeScript, Next.js, or Vite projects (`package.json`) — e.g., `straw`, `creative-production-studio` frontend, `Zak Intelligence OS` UI | Auto-detects `pnpm` vs. `npm`, installs locked dependencies, and runs `lint`, `typecheck` (or `tsc --noEmit`), `test`, and `build` whenever those scripts exist. |
| **[go-ci.yml](./go-ci.yml)** | Go CLI, desktop, or backend services (`go.mod`) — e.g., Go products (note: `zirc-client` already has its own `ci.yml` — preserve it!) | Checks formatting (`gofmt`), runs static analysis (`go vet ./...`), race-detector tests (`go test -race ./...`), and compiles (`go build ./...`). |
| **[static-docs-ci.yml](./static-docs-ci.yml)** | Static websites, docs-only workspaces, and early planning repos — e.g., `grow-prod`, `prodstud`, `sha`, `nlab`, `multarc` | Parses all JSON/YAML files, verifies internal Markdown links resolve, scans for accidental secret patterns, and runs `npm run build` if a static Vite/site build script exists. |

---

## Safety & Selection Rules
1. **Never overwrite working CI:** If a repository already has passing `.github/workflows/*.yml` files (such as `zirc-client`, `nexus`, `mechwise`, or `Zak-Intelligence-OS-Architecture-Planning`), inspect and preserve them first.
2. **Least privilege by default:** Every starter workflow declares `permissions: contents: read` so CI checks cannot silently modify code or releases.
3. **Fast & free-tier friendly:** Each workflow includes `concurrency` cancellation so pushing a second commit to a PR stops the outdated run immediately and saves GitHub Actions minutes.
4. **How to install:** Copy the chosen file into the target repository's `.github/workflows/ci.yml` (adjusting paths or Python/Node versions only if that project requires it) on a short-lived Pull Request, and verify the first CI run passes before merging.
