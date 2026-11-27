# Development & Testing Guide — <Project Name>

> **Plain-English purpose:** Everything needed for you or Antigravity to set up this repository, run the app locally, and verify tests cleanly.

---

## 1. Prerequisites
- Runtime / language version (e.g., Python 3.12+, Node.js 22+, Go 1.23+)
- Optional local tools (Docker, FFmpeg, etc., only if required)

## 2. Local Setup
```bash
# Clone & enter repo
git clone https://github.com/zakshub/<repo-name>.git
cd <repo-name>

# Copy environment template (never commit .env)
cp .env.example .env

# Install dependencies
<exact install command>
```

## 3. Environment Variables
Explain each required variable in `.env.example` (never put real secrets in documentation):
| Variable | Required? | Purpose (Plain English) |
| :--- | :---: | :--- |
| `EXAMPLE_VAR` | Yes / No | What it configures |

## 4. Running Locally
```bash
<exact start command>
```
Verify it is running at `<local URL or CLI command>`.

## 5. Running Tests, Linting & Builds
```bash
# Unit & integration tests
<exact test command>

# Lint / typecheck
<exact lint command>

# Production build
<exact build command>
```

## 6. Troubleshooting Common Issues
- **Issue 1:** Cause and quick fix.
