---
name: c-and-dotnet
roles: developer
use-when: C++, C#, F# or Windows desktop apps
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## C++ Standards and Testing
- Bind every resource to an object via RAII; avoid raw `new`/`delete`, `malloc`/`free`, and naked `lock()`/`unlock()`.
- Prefer `unique_ptr` over `shared_ptr`, `enum class` over plain `enum`, `nullptr` over `0`/`NULL`, and `'\n'` over `std::endl`.
- Default to `const`/`constexpr` variables and `const` member functions; make single-argument constructors `explicit`.
- Pass cheap types by value and expensive types by `const&`; return structs for multiple outputs instead of out-parameters.
- Follow Rule of Zero (no custom special members) or Rule of Five; give base classes a public virtual or protected non-virtual destructor.
- Throw custom exceptions by value and catch by reference; mark non-throwing functions `noexcept`.
- Never put `using namespace` at global scope in headers, call virtuals in constructors/destructors, or name `lock_guard`s anonymously.
- Test with GoogleTest/GoogleMock and CMake/CTest: `ctest --test-dir build --output-on-failure`, or filter with `--gtest_filter=Suite.Test`.
- Enable `-fsanitize=address,undefined` or `-fsanitize=thread` in CI, and use condition variables instead of `sleep` in concurrency tests.
## C# and .NET Patterns
- Use `sealed record` or `init`-only properties for immutable models, and pass `CancellationToken` through all async calls.
- Never block on async code with `.Result` or `.Wait()` (deadlock risk) and avoid `async void` outside event handlers.
- Run independent async calls concurrently with `Task.WhenAll`, and use `AsNoTracking()` for read-only EF Core queries.
- Bind config sections via `IOptions<T>`, validate inputs early with guard clauses, and return `Result<T>` for expected failures.
- Avoid mutable `static` state, `dynamic` in business logic, and `string.Format` inside loops.
## C# and F# Testing
- Run suites with `dotnet test`, filter with `--filter "FullyQualifiedName~Name"`, or collect coverage via `--collect:"XPlat Code Coverage"`.
- Use xUnit (`[Fact]`, `[Theory]`) with NSubstitute and a free assertion library (Shouldly or AwesomeAssertions; FluentAssertions 8+ is paid for business use), or FsUnit, Unquote and FsCheck in F#.
- In F#, prefer plain function stubs over heavy mocking; use `WebApplicationFactory` and `Testcontainers` for integration tests.
- Name tests by behavior (`Method_ExpectedResult_WhenCondition`) and use builder classes for complex test data.
- Never use `Thread.Sleep` in async tests, share mutable state across tests, or assert on `ToString()`/`sprintf` output.
## Windows Desktop E2E
- Automate WPF, WinForms, Win32/MFC, and Qt with `pywinauto` (`backend="uia"`), `pytest`, and Accessibility Insights for Windows.
- Assign stable `AutomationId`s first (`x:Name` in WPF, `AccessibleName` in WinForms, `objectName`/`accessibleName` in Qt); locate by `auto_id` before name or class.
- For Qt 5.7–5.14, set `QT_ACCESSIBILITY=1` before launch; if `set_edit_text` fails, fall back to `click_input()` + `keyboard.send_keys`.
- Isolate each test by redirecting `APPDATA`, `LOCALAPPDATA`, and `TEMP` to `tmp_path`, and cap hangs with `pytest-timeout` (`timeout = 60`).
- Use Windows Job Objects (`LIMIT_KILL_ON_JOB_CLOSE`) to reap child processes, or Windows Sandbox (`.wsb`) for clean-room CI runs.
- Never use `time.sleep()` to wait; use `wait("visible")`, `wait_not("visible")` or `wait_until()`.
## Check before done
- C++: no raw `new`/`delete`, no C-style casts, headers self-contained with include guards, and `ctest --output-on-failure` passes.
- .NET: no `.Result`/`.Wait()`, `CancellationToken` propagated, and `dotnet test` passes without skipped assertions.
- Desktop E2E: `AutomationId`s set, `tmp_path` sandbox active, no `time.sleep()` sync, and failure screenshots captured.
