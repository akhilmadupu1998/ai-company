---
name: perl-scripts
roles: developer
use-when: Perl code
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Modern Perl defaults
- Start every file with the `v5.36` pragma: it turns on `strict`, `warnings`, `say` and subroutine signatures.
- Use signatures with defaults (`sub connect_db($host, $port = 5432)`) instead of unpacking `@_`.
- Use postfix dereferencing (`$ref->@*`, `$ref->%*`) and `$obj isa 'My::Class'` (5.32+) for readability.
- Build classes with `Moo`, `Types::Standard`, and `namespace::autoclean` instead of raw blessed hashrefs.
- Use named captures (`$+{name}`) with `/x` and precompiled `qr//` patterns instead of positional `$1`, `$2`.
- Handle exceptions with `Try::Tiny` or native `try/catch` (5.40+); load dynamic modules via `Module::Runtime::require_module`.
- Manage dependencies with `cpanfile` and `carton install`, and run via `carton exec -- perl bin/myapp`.
- Avoid two-argument `open`, indirect object syntax (`new Foo`), `no strict 'refs'`, and string `eval`.
## Input, files, and processes
- Check the exit code of every command and stop loudly on failure. Lock scheduled scripts so two never overlap, and prove the result is usable: open the output, test-restore the backup.
- Old script: first save today's output for a few normal and odd inputs as tests, then fix one risk at a time. Strip line breaks from anything that goes into an email header.
- Run web or CGI scripts with `-T` taint mode; set `$ENV{PATH}` explicitly and delete `IFS`, `CDPATH`, `ENV`, `BASH_ENV`.
- Validate and untaint inputs using strict allowlist regexes and length bounds (e.g., max 10,000 chars); never rely on blocklists.
- Prevent ReDoS by avoiding nested quantifiers (`(a+)+`); use possessive quantifiers (`++`), atomic groups, or `alarm` timeouts.
- Open files with three-argument `open my $fh, '<:encoding(UTF-8)', $path` and `autodie`, or use `Path::Tiny` (`slurp_utf8`, `spew_utf8`).
- Prevent TOCTOU and traversal using `sysopen` (`O_WRONLY | O_CREAT | O_EXCL`), `Cwd::realpath` base-dir checks, `File::Temp`, and `flock`.
- Execute external commands with list-form `system(@cmd)`, `IPC::Run3`, or `Capture::Tiny`; never pass interpolated strings or backticks.
## Database and web safety
- Always use DBI `?` placeholders for values; validate dynamic `ORDER BY` columns and `ASC`/`DESC` against an allowlist.
- Encode output by context: `HTML::Entities::encode_entities`, `URI::Escape::uri_escape_utf8`, and `JSON::MaybeXS::encode_json`.
- Generate CSRF tokens with `Crypt::URandom::urandom(32)` + `encode_base64url`, and compare in constant time.
- Set `secure(1)` and `samesite('Lax')` on sessions, plus `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `CSP`, and `HSTS` headers.
## Testing and coverage
- Follow red-green-refactor with `Test2::V0` (`hash`, `array`, `bag`, `dies`, `lives`) and end every test file with `done_testing`.
- Isolate state inside `subtest` blocks using `my` variables and `File::Temp::tempdir(CLEANUP => 1)`.
- Test on the same database type as production when code relies on its features (free: a local install or Testcontainers); in-memory SQLite is only for simple logic.
- Mock external boundaries with `Test::MockModule` (auto-restores on scope exit) instead of monkey-patching symbol tables.
- Run tests with `prove -lr t/` (or `-j8` for parallel, `-lv` for verbose) and measure coverage with `cover -test` (aim for 80%+).
## Check before done
- Run `prove -lr t/` and confirm all tests pass with `done_testing` present.
- Run `perlcritic --severity 3 --theme security lib/` (and `--severity 4` in CI) with zero violations.
- Run `cover -test` to verify at least 80% coverage on `lib/`.
- Confirm no two-arg `open`, string `system`/backticks, string `eval`, or unparameterized SQL remain.
