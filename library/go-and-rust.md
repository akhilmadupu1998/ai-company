---
name: go-and-rust
roles: developer
use-when: Go or Rust programs
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Go design and concurrency
- Make zero values usable without setup, accept interfaces, return concrete structs, and define small interfaces in the consumer package.
- Wrap errors with `fmt.Errorf("...: %w", err)` and check them with `errors.Is` or `errors.As`; never ignore errors or use `panic` for control flow.
- Pass `context.Context` as the first parameter, never in a struct; use `errgroup.WithContext` or buffered channels with `select` on `ctx.Done()` to prevent goroutine leaks.
- Preallocate slices with `make([]T, 0, len(items))`, use `strings.Builder` or `strings.Join` instead of `+` in loops, and copy `buf.Bytes()` before returning from `sync.Pool`.
- Keep functions simple with early error returns, and use functional options or struct embedding for configuration.
- Avoid package-level mutable state and mixing value/pointer receivers on the same type.
## Go testing and verification
- Use table-driven tests with `t.Run`, mark helpers with `t.Helper()`, clean up with `t.Cleanup()`, and isolate files with `t.TempDir()`.
- Use `t.Parallel()` for independent subtests and `go test -count=10 ./...` to catch flaky tests; never use `time.Sleep()` in tests.
- Test HTTP handlers with `httptest.NewRequest` and `httptest.NewRecorder`.
- Run `go test -race -coverprofile=coverage.out ./...` and `go tool cover -func=coverage.out`, targeting 80%+ general coverage, 90%+ for public APIs, and 100% for critical logic.
- Benchmark allocations with `go test -bench=. -benchmem ./...` (calling `b.ResetTimer()` after setup) and fuzz inputs with `go test -fuzz=FuzzName -fuzztime=30s`.
- Run `gofmt -w .`, `go vet ./...`, and `golangci-lint run` to catch shadowed variables and unchecked errors.
## Rust design and concurrency
- Borrow `&T` or `&[u8]` instead of cloning, use `Cow<'_, str>` when mutation is conditional, and use `pub(crate)` to keep the `pub` surface minimal.
- Propagate errors with `Result` and `?`, using `thiserror` in libraries and `anyhow` with `.with_context(...)` in applications; never call `unwrap()` in production.
- Model valid states with enums and exhaustive `match` without `_` catch-alls on business logic, and use newtypes to prevent swapping primitive arguments.
- Prefer iterator chains over manual loops and `Option` combinators over nested `match`.
- Share state with `Arc<Mutex<T>>` or bounded `mpsc::sync_channel`, and never call `std::thread::sleep` inside async code (use `tokio::time::sleep`).
- Restrict `unsafe` to FFI or proven bounds with `// SAFETY:` comments, never to bypass the borrow checker.
## Rust testing and verification
- Place unit tests in `#[cfg(test)]` modules, integration tests in `tests/`, and executable examples in doc comments; prefer `assert_eq!` over `assert!`.
- Return `Result<(), Box<dyn std::error::Error>>` in tests to use `?`, and test `Result::is_err()` instead of `#[should_panic]` when possible.
- Use `rstest` for parameterized cases, `proptest` for property roundtrips, `mockall` (`#[automock]`) for trait mocks, and `#[tokio::test]` for async tests.
- Run `cargo bench` with Criterion (`black_box`) for performance-critical paths and `cargo test --doc` for doc tests.
- Run `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test`, and `cargo audit`.
- Check coverage with `cargo llvm-cov --fail-under-lines 80` (targeting 90%+ on public APIs and 100% on critical logic).
## Check before done
1. Go: `gofmt`, `go vet ./...`, and `go test -race ./...` pass with no data races or ignored errors.
2. Rust: `cargo fmt --check`, `cargo clippy -- -D warnings`, and `cargo test` pass with zero `unwrap()` in production paths.
3. Coverage: general code meets 80%+ (`go tool cover` or `cargo llvm-cov`), public APIs 90%+, and critical logic 100%.
