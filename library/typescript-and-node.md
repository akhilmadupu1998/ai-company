---
name: typescript-and-node
roles: developer
use-when: TypeScript, Node, NestJS, Prisma or Bun
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## TypeScript strictness and async safety
- Enable `strict`, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`, and `verbatimModuleSyntax` in `tsconfig.json`.
- Accept `unknown` at I/O boundaries and narrow with type predicates, assertion functions, or Zod schemas instead of `any` or `as` casts.
- Add explicit parameter and return types to exported functions, and mark non-mutated array or object parameters `readonly`.
- Use `Promise.allSettled` for independent fan-out, bound concurrency with a small worker pool, and thread `AbortSignal` for cancellation.
- Preserve failure chains with `new Error(message, { cause })`, and use `async` functions so errors always reject rather than throwing synchronously.
- Run `npx tsc --noEmit`, `npx eslint .`, and `npx vitest run` to catch type, lint, and runtime regressions.
## NestJS API boundaries
- Configure one global `ValidationPipe` in `bootstrap()` with `whitelist: true`, `forbidNonWhitelisted: true`, and `transform: true`.
- Keep controllers thin: validate params (e.g., `ParseUUIDPipe`), delegate business logic to injectable services, and return response DTOs.
- Never return raw ORM entities from endpoints; map them to DTOs so password hashes, tokens, and audit fields stay hidden.
- Place cross-cutting guards, interceptors, and a unified `ExceptionFilter` in `common/`, and validate env vars at boot via `ConfigModule.forRoot`.
- Reuse the same global pipes and filters in HTTP tests that you run in production.
## Prisma queries and migrations
- Bulk deletes and updates: count the matches first, stop if the number is surprising, then work in small batches. A scheduled job must be safe to run twice or overlap.
- Use `select` on hot paths to avoid over-fetching, and add `@@index` on foreign keys and columns used in `WHERE` or `ORDER BY`.
- For cursor pagination, fetch `take: limit + 1`, pop the extra row for `hasNextPage`, and add a unique secondary `orderBy` (e.g., `id`).
- `updateMany` and `deleteMany` return `{ count }`, not records. `@updatedAt` is filled by Prisma, not the database, so raw SQL must set it.
- Always pass a `where` clause to `deleteMany` to avoid wiping a table, and use `findFirstOrThrow` when filtering soft-deleted rows (`deletedAt: null`).
- Interactive `$transaction` times out after 5 seconds by default: keep external HTTP or email calls outside, and use only `tx` inside.
- Run `npx prisma migrate deploy` in CI, staging, and production (never `migrate dev`, which can reset the DB), and never edit applied migration files.
- Reuse one `PrismaClient` in development. Serverless needs a small pool: `max` on the driver adapter in Prisma 7, `connection_limit` in the URL in 6 and earlier.
## Bun runtime and testing
- Check `bun --version` before relying on flags; commit `bun.lock` and use `bun install --frozen-lockfile` in deploys.
- Prefer built-in `Bun.file`, `Bun.serve`, `bun:sqlite`, `Bun.sql`, `Bun.redis`, and `Bun.S3Client` before adding third-party packages.
- Run `bun run --filter <pkg-name> <script>` for monorepo workspaces and `bun run --env-file=.env` to load environment files.
- Check `bun test --help` for the installed version's flags. Test isolation is not a security sandbox.
## Check before done
- `npx tsc --noEmit` and `npx eslint .` pass with no `any` or unchecked `as` casts at I/O boundaries.
- NestJS `ValidationPipe` enforces `whitelist: true` and `forbidNonWhitelisted: true`, and endpoints return DTOs rather than raw entities.
- Raw SQL sets `updatedAt`, `deleteMany` includes `where`, and no external calls run inside `$transaction`.
- Production and CI use `npx prisma migrate deploy`, `bun.lock` is committed, and tests pass under `vitest run` or `bun test`.
