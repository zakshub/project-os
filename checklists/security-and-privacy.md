# Security and Privacy Checklist

> **Plain-English summary:** Protect your users, your personal data, your API bills, and your GitHub account. Check every applicable item before releasing software or making a private repository public.

---

## 1. Secrets & Credentials Protection
- [ ] Zero API keys, OAuth tokens, passwords, private certificates, or `.env` files committed anywhere in Git history.
- [ ] `.gitignore` explicitly excludes `.env`, `.env.*`, local databases with real data, private keys, and session files.
- [ ] `.env.example` documents required variable names with **dummy placeholder values only**.
- [ ] Production secrets live only in secure environment secret stores (GitHub Actions Secrets or host secret manager), never in source code or client-side browser bundles.
- [ ] Secrets are never printed to terminal logs, error responses, screenshots, or chat transcripts.

## 2. Authentication, Permissions & Access Control
- [ ] Sensitive endpoints and admin actions require proper authentication and authorization (never trust client-side UI hiding alone).
- [ ] Passwords (if used) are hashed with modern algorithms (`Argon2` or `bcrypt`), never stored in plain text.
- [ ] Tokens/sessions expire properly and use `HttpOnly`, `Secure`, and `SameSite` cookies where web cookies apply.
- [ ] Least-privilege principle applied for API tokens, database users, and GitHub Actions `permissions:` blocks.

## 3. Input Validation & Application Safety
- [ ] All user inputs, file uploads, query parameters, and external webhook payloads are validated and size-limited on the server.
- [ ] Database queries use parameterized queries or ORM bindings (preventing SQL injection).
- [ ] HTML rendering escapes untrusted text cleanly (preventing XSS).
- [ ] File uploads restrict allowed types, enforce max size, and never trust raw user filenames for filesystem paths (preventing path traversal).
- [ ] Rate limiting or spend caps protect AI/external API endpoints from abuse or runaway bills.

## 4. Dependencies & Supply Chain
- [ ] Dependencies are pinned/locked (`package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `go.sum`, etc.).
- [ ] Known critical vulnerabilities checked (e.g., `npm audit`, `pip-audit`, `govulncheck`, or GitHub Dependabot alerts).
- [ ] External downloaded code or third-party scripts were inspected before execution.

## 5. Privacy, Data Isolation & Personal Boundaries
- [ ] Only the minimum personal data needed for the product is collected.
- [ ] Personal, medical, financial, or confidential records never leak into public repositories, test fixtures, or third-party AI APIs without explicit authorization (use synthetic test data in repos!).
- [ ] Offline-only products (like `mechwise` or local `voicecity`) verify zero unintended outbound telemetry or cloud API calls.
- [ ] Error messages shown to users are friendly and never leak internal stack traces, file paths, or database queries.
- [ ] Data retention, export, and deletion expectations are documented for any multi-user product.
