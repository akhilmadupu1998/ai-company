---
name: django-apps
roles: developer
use-when: Django sites and background jobs
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Project structure and ORM
- Split settings into `base.py`, `development.py`, `production.py`, and `test.py`; keep `DEBUG = False` in `base.py` and `production.py`.
- Put business logic in a `services.py` layer wrapped in `@transaction.atomic` instead of crowding views or models.
- Prevent N+1 queries with `select_related()` for foreign keys and `prefetch_related()` for many-to-many relations.
- Use `bulk_create()` and `bulk_update()` for batch writes, and add `Meta.indexes` on frequently filtered or ordered columns.
- Connect signals in `AppConfig.ready()` so handlers register once at startup.
## Security and uploads
- Enforce HTTPS in production: `SECURE_SSL_REDIRECT = True`, `SESSION_COOKIE_SECURE = True`, `CSRF_COOKIE_SECURE = True`, `SECURE_HSTS_SECONDS = 31536000`, `SECURE_CONTENT_TYPE_NOSNIFF = True`, and `X_FRAME_OPTIONS = 'DENY'`.
- Require `AUTH_PASSWORD_VALIDATORS` with a minimum length of 12, and prefer `Argon2PasswordHasher` over default PBKDF2.
- Never pass user input into raw SQL f-strings or `mark_safe()`; use ORM queries, parameterized `raw()`, or `format_html(escape(...))`.
- Keep `CSRF_COOKIE_HTTPONLY = False` only if AJAX reads `csrftoken`, while keeping `SESSION_COOKIE_HTTPONLY = True`.
- Validate uploads by reading the first 2048 bytes with `python-magic` or `filetype`, matching MIME type to extension, and capping size (e.g., 5 MB).
## Background jobs with Celery
- Pass primary keys (`user.pk`) to tasks, never ORM model instances that can go stale before execution.
- Publish tasks after database commit using `delay_on_commit()` (Celery 5.4+) or `transaction.on_commit()` so workers never read uncommitted rows or run after rollback.
- Set `CELERY_WORKER_PREFETCH_MULTIPLIER = 1`, `CELERY_TASK_SOFT_TIME_LIMIT = 1500` (25 min), and `CELERY_TASK_TIME_LIMIT = 1800` (30 min) to avoid worker hoarding and hung tasks.
- Guard retries with `autoretry_for`, `retry_backoff=True`, `retry_jitter=True`, and `max_retries=5`; make tasks idempotent using atomic status checks or `select_for_update()`.
- Run only one `celery -A config beat` node in production to avoid duplicate schedules, and use an active-run lease if periodic tasks must not overlap.
## Testing with pytest
- Configure `pytest.ini` with `--reuse-db --nomigrations --cov=apps --cov-report=term-missing` and use `factory_boy` instead of manual fixture setup.
- Test on the same database type as production when code relies on its features (free: a local install or Testcontainers); in-memory SQLite is only for simple logic. In `test.py` use `MD5PasswordHasher` for speed and `CELERY_TASK_ALWAYS_EAGER = True` with `CELERY_TASK_EAGER_PROPAGATES = True`.
- Wrap requests that trigger `delay_on_commit()` in `django_capture_on_commit_callbacks(execute=True)` because `django_db` never commits transactions.
- Test real serialization, routing, and retries separately with the `celery_worker` fixture against a real broker; eager mode does not prove worker behavior.
- Target 90%+ coverage on models and services, 85%+ on serializers, and 80%+ overall.
## Check before done
1. Run `ruff check .`, `black . --check`, `isort . --check-only`, and `mypy .`.
2. Run `python manage.py makemigrations --check` and `python manage.py migrate --plan` to catch missing or conflicting migrations.
3. Run `pytest --cov=apps --cov-report=term-missing` and confirm coverage is at least 80%.
4. Run `python manage.py check --deploy`, `pip-audit`, and `bandit -r .` to catch insecure settings, vulnerable packages, and code issues.
5. Check `git diff` for leftover `print(`, `pdb`, `breakpoint()`, hardcoded secrets, or `DEBUG = True`.
