---
name: python-apps
roles: developer, data-analyst
use-when: Python code, tests or FastAPI services
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Python patterns and pitfalls
- Prefer EAFP (`try`/`except`) over LBYL, and catch specific exceptions; chain with `raise ... from e` instead of bare `except:`.
- Use `None` as the default for mutable arguments (`items=None`), check `is None` (not `== None`), and use `isinstance()` instead of `type() ==`.
- Manage files and transactions with `with` context managers; use `__slots__` on memory-heavy classes and `"".join()` instead of `+=` in loops.
- Stream large data with generators instead of building full lists; use `ThreadPoolExecutor` for I/O-bound work and `ProcessPoolExecutor` for CPU-bound work.
- Order imports as stdlib, third-party, local; export public symbols via `__all__` in `__init__.py` and avoid `from module import *`.
- Use `pathlib.Path` for paths, `@dataclass` for data containers, and `Protocol` for structural duck typing.
- Format, lint, type-check, and audit with `black .`, `isort .`, `ruff check .`, `mypy .`, `bandit -r .`, and `pip-audit`.
## Testing with pytest
- Follow red-green-refactor TDD; target 80%+ overall coverage and 100% on critical paths (`pytest --cov=mypackage --cov-report=term-missing`).
- Use `pytest.raises(Exc, match="...")` for expected errors, `tmp_path` for temporary files, and `@pytest.mark.parametrize(..., ids=[...])` for cases.
- Share fixtures in `conftest.py`, use `yield` fixtures for setup/teardown, and set `scope="module"` or `"session"` for expensive resources.
- Mock external calls with `@patch(..., autospec=True)` to catch signature mismatches, and `assert_awaited_once()` for async mocks.
- Separate slow or integration tests with markers (`pytest -m "not slow"`), and speed up debugging with `pytest -x`, `--lf`, or `--pdb`.
## FastAPI structure and data
- Keep route handlers thin and move business logic and transactions into a service layer; never put sync DB calls inside `async def` routes.
- Always set `response_model` on endpoints to avoid leaking PII, and separate `401` (invalid credentials) from `403` (inactive or unauthorized).
- Load config with `pydantic-settings` (`BaseSettings`), and validate schemas with Pydantic v2 (`model_config = {"from_attributes": True}`).
- Use `payload.model_dump(exclude_unset=True)` for `PATCH` updates, and cast JWT `sub` claims defensively (`int(subject)`).
- Share dependencies via `Annotated[T, Depends(...)]` type aliases, and use `lifespan` in `create_app()` to dispose the engine on shutdown.
## Async, databases, and API tests
- One slow request freezes everyone when blocking work runs inside `async def`. Use a thread for blocking calls, a process or background job for heavy work, and stream big results.
- Set a timeout on every outside call and a limit on size and rows. Check the fix by calling a fast route while the slow one runs.
- Rely on unique DB constraints and catch `IntegrityError` with `await db.rollback()` rather than race-prone pre-insert checks.
- Always add `.order_by(Model.id)` to `offset`/`limit` queries so pagination stays deterministic.
- Test on the same database type as production when code relies on its features (free: a local install or Testcontainers); in-memory SQLite is only for simple logic. Swap the session with `app.dependency_overrides[get_db]`.
- Test FastAPI endpoints with `httpx.AsyncClient(transport=ASGITransport(app=app), base_url="http://test")`.
- `ASGITransport` skips lifespan events; wrap `app` in `LifespanManager(app)` from `asgi-lifespan` when testing startup or shutdown handlers.
## Check before done
1. Run `ruff check .`, `mypy .`, and `pytest --cov=mypackage --cov-report=term-missing` with zero failures.
2. Run `bandit -r .` and `pip-audit` to catch security or dependency issues.
3. Confirm no bare `except:`, mutable default args, or `== None` checks remain.
4. Verify every FastAPI route declares `response_model` and paginated queries use `.order_by()`.
5. Confirm async tests override `get_db` and wrap `LifespanManager` if lifespan events are used.
