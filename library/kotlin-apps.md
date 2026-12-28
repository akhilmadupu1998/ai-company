---
name: kotlin-apps
roles: developer
use-when: Kotlin services and coroutines
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Kotlin & Type Safety
- Default to `val`, immutable collections, and `data class` `copy()` instead of `var` or mutable data classes.
- Never use `!!`; use safe calls (`?.`), Elvis (`?:`), or `require`/`check` preconditions.
- Model restricted hierarchies and API errors with `sealed class` or `sealed interface` for exhaustive `when`.
- Wrap domain IDs in `@JvmInline value class` for zero-overhead type safety.
- Use `asSequence()` for multi-step pipelines on large collections, and `@DslMarker` on custom DSLs.
## Coroutines & Flows
- Limit how many blocking calls run at once (`Dispatchers.IO.limitedParallelism(n)` or a `Semaphore`, no more than the connection pool) and wrap outside calls in `withTimeout`, plus a timeout on the driver itself.
- Never launch on `GlobalScope`; use `coroutineScope` for parallel `async` work or `supervisorScope` when child failures are independent.
- Never catch and swallow `CancellationException`; call `ensureActive()` in loops and clean up in `try/finally` with `withContext(NonCancellable)`.
- Use `SharingStarted.WhileSubscribed(5_000)` on `stateIn` to survive brief disconnects, and `MutableSharedFlow` for one-time events.
- Route CPU work to `Dispatchers.Default` and blocking I/O to `Dispatchers.IO` (JVM/Android only; inject dispatchers for KMP).
- Debounce search streams with `debounce(300)`, `distinctUntilChanged()`, and `flatMapLatest` or `mapLatest`.
## Ktor Services & Auth
- Keep routes thin: delegate business logic to services injected via Koin `by inject<T>()` and group protected routes in `authenticate("jwt") { }`.
- Configure `ContentNegotiation` with `ignoreUnknownKeys = true` and map exceptions to HTTP status codes in `StatusPages`.
- Validate request DTOs with `require` before calling services, and extract JWT claims via `principal<JWTPrincipal>()`.
- For WebSockets, set `pingPeriod` and `timeout` to `15.seconds`, cap `maxFrameSize` at `64 * 1024`, and snapshot connection sets under `synchronized`.
## Exposed & Database
- Wrap Exposed queries in its suspend transaction (`newSuspendedTransaction`; renamed in 1.0, so check the version).
- Configure HikariCP with `isAutoCommit = false`, `TRANSACTION_READ_COMMITTED`, and `validate()`.
- Run Flyway migrations from `classpath:db/migration` before connecting Exposed. Use `baselineOnMigrate` only once, to adopt a database that already has tables.
- Escape `\`, `%`, and `_` in user input before `like` queries to prevent wildcard injection.
- Hide Exposed behind a repository interface so tests can use a fake. Test on the same database type as production when code relies on its features (free: a local install or Testcontainers); H2 is only for simple logic.
## Testing & Coverage
- Write Kotest specs (`FunSpec`, `StringSpec`, `BehaviorSpec`) with MockK `coEvery`/`coVerify` for suspend functions.
- Test coroutines and Flows with `runTest`, `advanceTimeBy`, and `advanceUntilIdle` instead of `Thread.sleep()`.
- Use Ktor `testApplication { }` with `createClient` and `ContentNegotiation` to test routes, status codes, and JWT auth.
- Run `./gradlew test`, `./gradlew koverHtmlReport`, and `./gradlew koverVerify` (80% minimum bound).
- Run `./gradlew detekt` and `./gradlew ktlintCheck` for static analysis and formatting.
## Check before done
1. Verify no `GlobalScope`, `!!`, or swallowed `CancellationException` exists in the diff.
2. Confirm all Exposed queries run inside a suspend transaction and `like` inputs are escaped.
3. Run `./gradlew test koverVerify detekt ktlintCheck` and confirm all checks pass.
