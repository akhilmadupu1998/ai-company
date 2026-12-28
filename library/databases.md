---
name: databases
roles: developer, architect
use-when: database design, slow queries, caching or migrations
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Schema and Indexing
- In PostgreSQL, use `bigint`, `text`, `timestamptz`, and `numeric(10,2)` instead of `int`, `varchar(255)`, `timestamp`, and `float`.
- Order composite indexes with equality columns before range or sort columns, and add `INCLUDE` or `WHERE` clauses for covering or partial indexes.
- In PostgreSQL RLS policies, wrap auth calls in a subquery (`(SELECT auth.uid()) = user_id`) to avoid per-row re-evaluation.
- In MySQL/MariaDB, check `SELECT VERSION()` first: MySQL prefers row aliases (`AS new`) in `ON DUPLICATE KEY UPDATE`, while MariaDB uses `VALUES(col)`.
- Default MySQL tables to `utf8mb4`, `BIGINT UNSIGNED`, `DECIMAL`, and app-managed UTC `DATETIME`; index foreign keys and generated JSON columns.
- In ClickHouse, use `MergeTree` (or `ReplacingMergeTree` / `AggregatingMergeTree`), partition by month (`toYYYYMM`), order by filtered columns first, and use `LowCardinality` for repeated strings.
## Queries and Throughput
- Replace deep `OFFSET` pagination with cursor/keyset pagination (`WHERE id > $last_id` or `(created_at, id) < (?, ?)`).
- Inspect slow paths with `EXPLAIN` (watch for `type=ALL`, `Using filesort`, `Using temporary`), `pg_stat_statements` (`mean_exec_time > 100`), and ClickHouse `system.query_log`.
- Set `statement_timeout = '30s'` and `idle_in_transaction_session_timeout = '30s'` in PostgreSQL; keep MySQL `pool_recycle` (e.g., 240s) below `wait_timeout` (300s) with `pool_pre_ping`.
- Never route read-after-write flows to lagging read replicas; lock rows in deterministic order across transactions to prevent deadlocks.
- In ClickHouse, batch inserts (`JSONEachRow`), pre-aggregate with materialized views (`sumState`/`sumMerge`), and avoid `SELECT *` or `FINAL`.
- For large backfills or ETL, separate extraction, network, load, transform, and live-tail growth; use manifests/checkpoints for idempotent retries and benchmark batch sizes.
## Caching and Queues
- Always set a TTL on Redis keys and configure eviction (such as `allkeys-lru` or `allkeys-lfu`) to prevent unbounded memory growth.
- Never run `KEYS *` in production (use `SCAN`) and avoid storing blobs over 100KB in Redis.
- Prevent cache-miss stampedes by acquiring a lock and re-checking the cache before querying the database.
- For single-node Redis locks, use `SET lock:key token PX 5000 NX` and release only via a Lua script checking the token.
- Use Redis Streams (`XREADGROUP` / `XACK`) instead of Pub/Sub when you need durable delivery, or `FOR UPDATE SKIP LOCKED` for SQL job queues.
## Safe Migrations
- Keep production migrations forward-only and immutable once deployed; never mix DDL schema changes and DML data backfills in one migration.
- Build indexes with `CREATE INDEX CONCURRENTLY` outside transaction blocks so writes are not blocked.
- Bound `ALTER TABLE` waits with `lock_timeout`, and add new columns as nullable or with a non-volatile default (PostgreSQL 11+ avoids table rewrites).
- Use expand-contract for zero-downtime renames: add the new column, dual-write, backfill in committed primary-key batches, verify zero mismatches, switch reads, then drop the old column later.
- Remove all application code references to a column before dropping it in a subsequent migration.
## Check before done
- Run `EXPLAIN` on changed queries and verify no full table scans or unindexed foreign keys remain.
- Check `pg_stat_user_tables` for dead tuples (`n_dead_tup > 1000`) or `SHOW ENGINE INNODB STATUS` after lock waits.
- Confirm every Redis key has a TTL and connection pools recycle below server timeouts.
- Verify migrations ran against production-sized data with separate schema and backfill steps.
- Record a hard accounting check for data pipelines: source files, raw/derived row counts, and max timestamps must match the manifest.
