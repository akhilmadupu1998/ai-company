---
name: threat-modeling
roles: architect, devops-security
use-when: Anything with logins, personal data, payments, uploads, outside links or AI output
learned-from: addyosmani/agent-skills@702dac3, affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Five-minute model
1. Draw where data crosses from "not ours" to "ours".
2. Name what is worth stealing or breaking.
3. At each crossing ask: could someone fake who they are, change it, deny doing it, read it, block it, or gain more rights?
4. Write "how would I misuse this?" for each feature. That becomes its first test.
Trust follows **who wrote** a value, not how it arrived: file names, command arguments and AI output count as outside data.
## Must-haves
- Every request checks that this user owns this record, not only that they are logged in.
- Database row rules limit rows, not columns. Block users from editing their own role, balance or plan.
- Logins: about 10 tries per 15 minutes, counted in a shared store.
- Fetching a user's link: allow known hosts only, block private and local addresses, don't follow redirects.
- Uploads: check the real file type, cap size, re-encode images, serve from another domain.
- AI output never goes straight into a query, a command, a file path or the page. A system prompt is not a lock: messages and web pages can steer the AI. Give it only this user's data, the fewest powers, and a person's yes for money or deletion.
- Delete commands on computed paths: resolve the path, confirm it sits inside the allowed folder, stop if unsure.
## Secrets and packages
- A key that reached GitHub: replace it first, clean history second.
- New packages: block install scripts, read them, then allow. No automatic "force fix".
- `~/ai-company/tools/use code <folder>` checks patterns, packages and leaked keys.
## Personal data
Why we have it, how long, how it is deleted, including backups and logs.
## Report
Only what you can show being abused, with steps. Test on a copy, never the live service.
