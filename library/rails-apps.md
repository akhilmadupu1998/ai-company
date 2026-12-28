---
name: rails-apps
roles: developer
use-when: Ruby on Rails sites
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Architecture and directories
- Keep code in standard `app/` folders (`models/`, `controllers/`, `views/`, `components/`, `services/`, `forms/`, `queries/`, `jobs/`, `mailers/`, `helpers/`, `policies/`, `channels/`) and put generic code in `lib/`, not `app/lib/`, `app/utils/`, or `app/managers/`.
- Split controllers past ~80 lines or actions past ~10 lines into smaller controllers or domain-namespaced services (`Invoices::Create`, not `InvoiceCreator` or `Invoices::Manager`) with `.call` returning a Result object.
- Wrap multi-record writes in `ApplicationRecord.transaction`; log notification failures instead of rolling back the primary save.
- Keep models under ~200 lines and ~30 methods; use enums instead of `UserRole` or `OrderStatus` models, and limit callbacks to data normalization like `before_validation`.
- Extract concerns only when shared by at least two unrelated models, and avoid `default_scope` on critical models.
## Queries, forms, and views
- Move scopes with more than 3 chained conditions or parameters into composable query objects that accept a `scope:` argument.
- Prevent N+1 queries with `includes` (`preload` for separate queries, `eager_load` for JOINs, `strict_loading` to catch lazy loads).
- Use `counter_cache: true` instead of `COUNT(*)` queries on associations.
- Use `ActiveModel::Model` form objects instead of `accepts_nested_attributes_for` when a form spans multiple models or needs conditional validation.
- Prefer `ViewComponent` over partials when view logic has conditionals, more than 2 arguments, or reuse in more than 3 places.
- Use Hotwire (Turbo Frames, Turbo Streams, Stimulus) for server-rendered pages; reserve React or Vue for full SPAs.
## Background jobs and Rails 8 defaults
- Offload slow work to Solid Queue (default in Rails 8 for modest throughput, alongside Solid Cache, Solid Cable, and Kamal) or Sidekiq at high scale.
- Pass record IDs rather than objects to jobs and re-scope lookups inside `perform`.
- Set `retry_on` and `discard_on` explicitly, and enforce idempotency with a unique index and `create_or_find_by!`.
## Security, auth, and input
- Configure `config.force_ssl = true`, `config.hosts`, `cookies_same_site_protection = :lax`, and `filter_parameters` in production.
- Generate session auth with `bin/rails generate authentication` (or Devise for OAuth/MFA); use `User.authenticate_by`, `reset_session` on login or privilege change, 12+ character passwords, and `generates_token_for` (15-minute expiry) for resets.
- Scope every record lookup to `current_user` or authorize with Pundit (`after_action :verify_authorized`), and use `params.expect` or `permit` without `admin`, `role`, `user_id`, or `account_id`.
- Allowlist `order`, `pluck`, `group`, and `select` inputs, escape `LIKE` terms with `sanitize_sql_like`, and never interpolate raw SQL strings.
- Avoid `html_safe` and `raw` on user input; use `sanitize`, `json_escape` in `<script>` tags, `URI::HTTP` checks on links, and a strict Content Security Policy.
- Keep CSRF enabled (only exempt webhooks with `secure_compare` HMAC verification) and rate-limit auth with `rate_limit` (`rack-attack` on 7.1).
- Verify uploaded file bytes rather than `blob.content_type`, authorize Action Cable connections and channels, and read secrets via `Rails.application.credentials` or `ENV.fetch`.
## Check before done
- Controllers are under ~80 lines, models under ~200 lines, and multi-model writes sit in transacted services.
- Queries use `includes` or query objects, jobs take IDs and are idempotent, and concerns serve 2+ unrelated models.
- `force_ssl`, `config.hosts`, `filter_parameters`, and session rotation on login are configured.
- Every lookup is user-scoped or policy-checked, permit lists exclude roles/IDs, and SQL/XSS inputs are allowlisted or escaped.
- `bundle exec bundle-audit check --update` and `bundle exec brakeman --no-progress` pass with no new warnings.
