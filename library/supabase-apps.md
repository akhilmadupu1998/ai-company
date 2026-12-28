---
name: supabase-apps
roles: developer, devops-security
use-when: apps that use Supabase for login, data or files
learned-from: supabase/agent-skills@c9be0e9
updated: 2026-12-28
---

Supabase changes often: check its changelog and docs (Context7) first. New projects can cost money after the free tier; creating one needs the Owner's yes.
## Who can see what
- Every table the browser can reach has Row Level Security on, `public` included. On with no rule means nobody gets in; off means everybody does.
- `to authenticated` only says "signed in". Add whose row it is: `using ((select auth.uid()) = user_id)`.
- Updates need `using` **and** `with check`, or someone can hand their row to another person. They also need a read rule, or they change 0 rows without an error.
- Rows and access are separate: a new table may also need a `grant` before the app sees it.
- Never decide permissions from `user_metadata`; users can edit it. Use `app_metadata` or a table, and remember a signed-in token can be out of date.
## Ways around the rules
- Views skip them. Use `with (security_invoker = true)`.
- `security definer` functions skip them and anyone may call them. Avoid; otherwise keep them out of `public`, check the user inside, set `search_path`, and revoke public use.
- The `service_role` or secret key skips everything. Server only. Anything named `NEXT_PUBLIC_` or `VITE_` is public.
## Login and files
- Deleting a user doesn't end their sessions. Sign them out first and keep tokens short.
- Replacing a file needs insert, select and update rules. Private files: private bucket and links that expire.
- Allow only our own redirect addresses.
## Changes
- Work on a local or test project. Each change is a migration file made by the CLI; never edit one already used.
- Look commands up with `--help`. Run the security and speed advisors before release.
- After 2-3 failed tries stop, read the logs and docs, and try another way.
## Check
Signed out, as user A and as user B: read, add, change and delete each other's rows and files. Search the built website for secret keys. Restore a backup once.
