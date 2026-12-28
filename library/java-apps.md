---
name: java-apps
roles: developer
use-when: Java, Spring Boot or Quarkus services
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Core Java & Framework Setup
- Detect the framework from the build file (`spring-boot` vs `quarkus`) to apply `*Controller` vs `*Resource` naming and `application.yml` vs `application.properties` conventions.
- Prefer Java 17+ `record` types and `final` fields for immutability; return `Optional` from `find*` methods and transform with `map`/`orElseThrow` instead of `.get()`.
- Use constructor injection (`@Service` in Spring; `@ApplicationScoped` with `@Inject` or `@RequiredArgsConstructor` in Quarkus); avoid `@Autowired` field injection and `@Singleton` when interception or lazy init is needed.
- Keep Quarkus reactive `Uni`/`Multi` pipelines non-blocking, never call blocking methods inside them, and use `Uni.memoize()` instead of subscribing twice.
- Centralize error handling with `@RestControllerAdvice`/`@ControllerAdvice` (Spring) or `ExceptionMapper`/`@ServerExceptionMapper` (Quarkus); enable `spring.mvc.problemdetails.enabled=true` on Spring Boot 3+.
- In Quarkus, pick one HTTP stack (`resteasy-reactive` or classic) and one Panache style (active-record or repository) per bounded context; use `@ConfigMapping` for type-safe build-time config.
- Use `@EnableCaching`/`@Cacheable` (Spring) or `@CacheResult`/`@CacheInvalidate` (Quarkus), and `@Async` or `CompletableFuture` with an injected `ExecutorService` for async work.
## Persistence: JPA & MyBatis
- Keep `@Transactional` (and `@Transactional(readOnly = true)` for reads) at the service layer, never across remote API calls; use Flyway or Liquibase instead of Hibernate auto-DDL in production.
- Default JPA collections to lazy loading, use `JOIN FETCH` or interface/DTO projections to prevent N+1 queries, and tune HikariCP (`maximum-pool-size=20`, `minimum-idle=5`, `connection-timeout=30000`).
- In MyBatis, bind values with `#{...}`; only use `${...}` for values from a closed allowlist (such as sort columns), and never call `commit()`, `rollback()`, or `close()` on a Spring-managed `SqlSession`.
- Handle empty `ids` lists at the service boundary before calling MyBatis `<foreach>` so an empty list cannot silently drop the `IN` predicate.
- Use keyset pagination (e.g., `(created_at, id) < (:lastCreatedAt, :lastId)`) with a unique tie-breaker for deep pages, and `ExecutorType.BATCH` in bounded chunks for bulk writes.
- Never run `EXPLAIN ANALYZE` by default on slow queries; run `EXPLAIN` only against an approved non-production read-only target.
## Security & Input Validation
- Validate all request DTOs with Bean Validation (`@Valid`, `@NotBlank`, `@Size`, `@Email`, `@FutureOrPresent`) and derive `tenantId` or actor IDs from the authenticated principal, never from request fields.
- Enforce RBAC with `@EnableMethodSecurity` + `@PreAuthorize` (Spring) or `@RolesAllowed` + `SecurityIdentity` (Quarkus), and hash passwords with BCrypt (cost factor 12 in Spring) or `BcryptUtil`.
- Disable CSRF only for stateless Bearer-token APIs; keep it enabled for browser sessions with `httpOnly`, `Secure`, `SameSite=Strict` cookies.
- Restrict CORS origins explicitly (never `*` in production) and set security headers (`X-Frame-Options`, `X-Content-Type-Options: nosniff`, `Strict-Transport-Security`, `Content-Security-Policy`).
- Never trust `X-Forwarded-For` directly for rate limiting; use `request.getRemoteAddr()` with `server.forward-headers-strategy=NATIVE`/`FRAMEWORK` (Spring) or `quarkus.http.proxy.proxy-address-forwarding=true` (Quarkus).
- Keep secrets out of `application.yml`/`.properties` using env vars or Vault, and scan dependencies in CI (`mvn org.owasp:dependency-check-maven:check` or `./gradlew dependencyCheckAnalyze`).
## Testing & Observability
- Follow TDD (failing test, minimal code, refactor) targeting 80%+ coverage with JaCoCo (`mvn -T 4 test`, `mvn verify`, or `./gradlew test jacocoTestReport`).
- Use JUnit 5, Mockito, and AssertJ (`assertThat`, `assertThatThrownBy`) for fast unit tests; reserve `@SpringBootTest` and `@QuarkusTest` for integration tests.
- Use `@WebMvcTest` + `@MockitoBean` (`@MockBean` before Spring Boot 3.4) for controllers, `@DataJpaTest` + Testcontainers for JPA, and `@InjectMock` + Dev Services for Quarkus.
- Log structured JSON (SLF4J/Logback or JBoss Logging) without secrets, tokens, or PII; add Micrometer metrics/tracing and `@Readiness`/`@Liveness` health checks in Quarkus.
## Check before done
- Constructor injection used throughout; no blocking calls inside Quarkus `Uni`/`Multi` pipelines.
- All inputs validated with `@Valid`; SQL queries parameterized (`#{}` or JPA/Panache) with no string concatenation.
- Secrets externalized, CORS/security headers configured, and rate limiting uses `getRemoteAddr()`.
- Unit, slice, and integration tests pass with JaCoCo coverage verified and no sensitive data in logs.
