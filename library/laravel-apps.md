---
name: laravel-apps
roles: developer
use-when: PHP and Laravel sites
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Architecture and Eloquent
- Keep controllers thin: route validated `FormRequest` data (via DTOs) into single-purpose `Actions` or `Services`, not fat controllers.
- Use `Route::scopeBindings()` on nested routes so child models are automatically scoped to their parent, preventing cross-tenant access.
- Eager-load relations with `with([...])` and enable `Model::preventLazyLoading(!app()->isProduction())` in `AppServiceProvider::boot()` to catch N+1 queries early.
- Use either a global scope or a named scope for a filter, not both, unless you intend layered filtering.
- Wrap multi-step writes in `DB::transaction(...)` and use `enum` or `Attribute` casts for strict domain types.
- Write migrations as anonymous classes (`Y_m_d_His_*.php`) with `down()` methods; queue slow work (exports, webhooks) in idempotent jobs.
## Security and Auth
- Every record is loaded through its owner (`$request->user()->invoices()->findOrFail($id)`) or checked by a Policy. Test that client A gets a 403 or 404 for client B's records.
- Never set `APP_DEBUG=true` or commit `.env` in production; validate required config keys at boot and enforce `URL::forceScheme('https')`.
- Set `trusted_proxies` to specific CIDR ranges (never `*`) to block `X-Forwarded-*` header spoofing.
- Avoid `$guarded = []` and `Model::create($request->all())`; whitelist `$fillable`, hide secrets in `$hidden`, and pass only `$request->validated()` or `$request->safe()->only(...)`.
- Parameterize all raw SQL (`whereRaw('email = ?', [$input])`); never interpolate variables into `DB::select`, `orderByRaw`, or `groupByRaw`.
- Regenerate the session on login (`$request->session()->regenerate()`) and invalidate + regenerate the CSRF token on logout.
- Escape Blade output with `{{ }}` and `@js($data)` for scripts; never render user input with `{!! !!}` unless purified with a whitelist.
- Set Sanctum token expiration (e.g. `60 * 24` minutes), enforce `abilities:` middleware, and rate-limit auth (`5/min`) and API (`60/min`) routes.
- Store sensitive uploads on a private disk, validate `mimes`, `extensions`, and `max` size, and serve downloads via `temporaryUrl()` after `$this->authorize()`.
## Testing and Fakes
- Test on the same database type as production when code relies on its features (free: a local install or Testcontainers); in-memory SQLite is only for simple logic. In `phpunit.xml` set `QUEUE_CONNECTION=sync`, `CACHE_STORE=array`, `BCRYPT_ROUNDS=4`.
- Use `RefreshDatabase` and model factories (with states and sequences) instead of manual `create()` calls.
- Test authorization boundaries (`assertForbidden()`), validation errors (`assertSessionHasErrors()`), and Sanctum tokens (`withToken($token)`).
- Mock external boundaries with `Http::fake()`, `Mail::fake()`, `Notification::fake()`, `Queue::fake()`, `Event::fake()`, and `Storage::fake()`.
- Aim for 80%+ overall coverage (`vendor/bin/pest --coverage --min=80`), with 95%+ on models and policies.
## Verification and Deploy
- Run checks in order: `composer validate`, `composer dump-autoload -o`, `vendor/bin/pint --test`, and `vendor/bin/phpstan analyse` (or `psalm`).
- Run `XDEBUG_MODE=coverage php artisan test --coverage` and `composer audit` before merging.
- Preview migrations with `php artisan migrate --pretend` and `php artisan migrate:status` before applying them.
- Warm production caches (`php artisan optimize:clear`, `config:cache`, `route:cache`, `view:cache`) and verify `storage/` and `bootstrap/cache/` are writable.
- Inspect `php artisan schedule:list`, `php artisan queue:failed`, and `php artisan queue:monitor default --max=100` (or `horizon:status`).
## Check before done
- Confirm `APP_DEBUG=false`, `APP_KEY` is set, and no secrets or `.env` files are committed.
- Confirm `vendor/bin/pint --test`, static analysis, `php artisan test`, and `composer audit` all pass.
- Confirm `php artisan migrate --pretend` and `config:cache` succeed without errors.
- Confirm failed queues are clear and authorization policies cover all new endpoints.
