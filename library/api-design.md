---
name: api-design
roles: architect, developer
use-when: designing or connecting APIs
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Endpoints, status codes, and paging
- Name URLs with plural, lowercase, kebab-case nouns (e.g., `/api/v1/team-members`), reserving verbs for non-CRUD actions like `POST /orders/:id/cancel`.
- Return `201` with a `Location` header on creation, `204` for empty deletes, `422` for validation failures, `409` for conflicts, and `429` with `Retry-After` on rate limits.
- Distinguish `401` (missing/invalid auth) from `403` (forbidden), and never return `200` with an error payload.
- Use cursor pagination (`WHERE id > :cursor LIMIT N+1` to detect `has_next`) for large or live feeds; use offset pagination only for small datasets (<10K) or page-number search.
- Support bracketed filters (`price[gte]=10`), `-` sort prefixes (`sort=-created_at`), and sparse fieldsets (`fields=id,name`).
- Include `X-RateLimit-Limit`, `X-RateLimit-Remaining`, and `X-RateLimit-Reset` headers.
- Start at `/api/v1/`, keep at most 2 active versions, announce public deprecations 6 months ahead with a `Sunset` header, and return `410` after sunset.
## Contracts and schema verification
- Keep one canonical, version-controlled contract (OpenAPI, AsyncAPI, Protobuf, or JSON Schema) per boundary; never maintain separate copies in wikis, mocks, and serializers.
- Define required fields, nullability, enum values, and error shapes explicitly; never expose raw `SELECT *` database rows.
- Generate consumer types from the contract (`npm run generate:api-types`) and configure DB drivers to return large IDs as strings or bigints before serialization.
- Validate real serialized provider outputs, including empty lists, nulls, and error paths, against the contract; compile-time type casts alone hide runtime drift.
- Update and review the contract diff before changing implementation; resolve `$ref` targets only from allowlisted paths and run generators without network or secret access.
## Connectors and clean boundaries
- Inspect at least 2 existing in-repo connectors before writing a new one so layout, config validation, auth, pagination, retries, and registry wiring match the codebase.
- Keep domain entities and use cases free of framework, ORM, or HTTP `req`/`res` types; model external APIs and storage as outbound port interfaces.
- Translate between protocol/DB shapes and domain types inside inbound and outbound adapters, and wire concrete adapters together in one composition root.
- Unit test use cases with fake ports, integration test adapters against real dependencies, and wrap legacy services behind outbound ports when migrating slice by slice.
## Errors and retries
- Extend a base `AppError` with a machine-readable `code` and HTTP status, returning `{ error: { code, message, details? } }` to callers while logging full context server-side.
- Use a typed `Result` return (`{ ok: true; value } | { ok: false; error }`) for expected failures like parsing or external calls instead of throwing.
- Never swallow errors in `catch` blocks; handle, re-throw, or log every failure, and keep stack traces and SQL details out of user-facing messages.
- Retry only temporary failures (network, 5xx, 408, 429) with exponential backoff and jitter, about 3 tries; obey `Retry-After`. Don't retry other 4xx, or a non-repeatable write without an idempotency key.
## Check before done
- URLs use plural kebab-case nouns, semantic status codes, rate-limit headers, and cursor or offset pagination.
- One canonical contract drives generated consumer types and runtime provider response checks.
- Large IDs are serialized as strings/bigints and no raw database rows leak at the boundary.
- New connectors match existing repo patterns, registry wiring, and port/adapter boundaries.
- Use cases are tested with fake ports and adapters are tested against real dependencies.
- Errors use `{ error: { code, message } }`, log full context, and only temporary failures are retried.
- Breaking changes have a versioning or migration plan with a `Sunset` header.
