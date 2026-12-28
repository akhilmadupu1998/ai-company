---
name: web-security
roles: devops-security, developer
use-when: security review of a website or app we own
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Start here
1. Write down which sites are ours or that we have written permission to test. Test only those, on a test copy where possible.
2. Make two ordinary accounts and one admin. Signed in as A, try to open, change and delete B's orders, files and profile by changing the ID. This is the most common serious hole and scanners miss it.
3. Then work through the sections below, biggest harm first.
## Secrets, input, and data
- Load secrets from environment variables and gitignore `.env.local`; if a secret hits git history, rotate it immediately since rewriting history does not revoke it.
- Validate all inputs with strict schemas (whitelist, not blacklist) and use parameterized queries; never concatenate user input into SQL.
- Verify file uploads server-side by magic bytes, not client MIME or filename: enforce a 5MB cap, decode and re-encode images (with pixel limits and EXIF auto-orient) to strip metadata, store outside the web root, and serve with `X-Content-Type-Options: nosniff`.
- Apply rate limits to all APIs (e.g., 100 requests per 15 minutes) and stricter caps on expensive routes like search (10 per minute).
- Redact passwords, tokens, and card details from logs; return generic 500 errors without stack traces or internal paths.
- Run `npm audit` and `npm ci` against committed lockfiles; if handling Solana payments, verify Ed25519 signatures via `tweetnacl` and confirm finalized on-chain transfers with a unique order reference and replay check.
## Auth, sessions, and browser policy
- Store session tokens in `HttpOnly; Secure; SameSite=Lax` cookies, never `localStorage`; enforce role checks server-side before sensitive actions.
- Enable Row Level Security on all tables, revoke broad `UPDATE`/`INSERT` from `PUBLIC`, `anon`, and `authenticated`, and grant column-level updates only on safe profile fields.
- Protect cookie-authenticated state changes with session-bound CSRF tokens or `Sec-Fetch-Site` checks accepting `same-origin`/`none` (and `Origin`/`Referer` fallback), since `SameSite=Lax` still allows sibling subdomains.
- Sanitize user HTML with `DOMPurify` and set a strict `Content-Security-Policy` (`default-src 'self'`, `object-src 'none'`, `frame-ancestors 'none'`, `base-uri 'self'`) without `'unsafe-inline'` or `'unsafe-eval'` (nonces do not block `eval()`).
- Enforce HTTPS redirects (`301`/`308`) with `Strict-Transport-Security: max-age=31536000`; add `includeSubDomains` only if all subdomains support HTTPS, and `preload` only as an explicit decision.
- Set `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, and `Referrer-Policy: strict-origin-when-cross-origin`.
## Edge, cache, and exposed files
- Block `/.git`, `/.npmrc`, `/.yarnrc.yml`, `/docker-compose.yml`, `/package.json`, lockfiles, and `.js.map` files with `404` or `403` (a `403` on `/.git/` alone is not enough if `/.git/HEAD` returns `200`).
- Test CORS with `Origin: https://evil-probe.invalid`; flag reflecting that origin with `Access-Control-Allow-Credentials: true` on authenticated endpoints.
- Test cache poisoning (`X-Forwarded-Host`) on staging, or on our live site only with a unique cache-busting query and proof that it is part of the cache key.
- Add `integrity="sha384-..."` and `crossorigin="anonymous"` to third-party scripts, publish `/.well-known/security.txt` (RFC 9116), and verify AI crawlers via FCrDNS, published IP ranges, or RFC 9421 signatures rather than `User-Agent`.
## Triage and exploitability
- Run `semgrep --config=auto --severity=ERROR --severity=WARNING --json` as triage input, then trace real entrypoints end-to-end to prove user input reaches a dangerous sink.
- Prioritize remotely reachable flaws: SSRF, auth bypass, deserialization or upload-to-RCE, SQL/command injection, path traversal, and auto-triggered XSS.
- Deprioritize local-only `pickle.loads`/`eval()`, hardcoded `shell=True`, self-XSS, and test-only code.
- Confirm exploitability with the smallest safe PoC before filing or fixing.
- Note that perimeter checks cannot verify object-level authorization (IDOR), session revocation, or internal logging; test those with authenticated multi-role integration tests.
## Check before done
- Secrets are in env vars, `.env.local` is gitignored, and `npm audit` is clean.
- Inputs use schemas, SQL is parameterized, and uploads are decoded/re-encoded server-side.
- Cookies are `HttpOnly; Secure; SameSite=Lax`, CSRF is enforced, and CSP omits `'unsafe-eval'`.
- `/.git/HEAD`, lockfiles, `.npmrc`, and `.js.map` return `404`/`403`, and errors hide stack traces.
- Rate limits, CORS, and cache-key isolation are verified against staging or test instances.
- Authenticated multi-role tests cover IDOR, privilege escalation, and session revocation.
