---
name: backend-build
roles: developer
use-when: Building server code, APIs or integrations
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## API manners
- Names are plural nouns. 201 for created, 204 for deleted. Never "200 OK" with a failure inside.
- One error shape: code, message, details. Full detail goes to our log, a plain message to the user.
- Not logged in 401, not yours 403, bad input 400 or 422, too many 429 with when to retry.
- Lists are paged from day one. Fetch one extra row to know if there is a next page.
- Adding a field is safe. Renaming, removing or changing a type is a new version.
## Data
- Ask for the columns you need. Load related records in one query, not one per row.
- Check ownership on every single-record route.
- Cache only with a plan for when it goes stale.
## Outside services
- Set a timeout on every call. Retry at most 3 times, waiting longer each time with some randomness.
- Don't retry a request the other side rejected as wrong. Only retry payments and sends with a repeat-safe key.
- Rate limits and counters live in a shared store, not in one server's memory.
## Logs
Structured, with event name and request id carried through the whole run. No passwords, tokens or full personal details.
## Done when
Wrong input, double submit, slow partner and wrong owner are each tested.
## Also
- Check what the person may do, not only that they are signed in.
- Slow work that isn't urgent goes to a background queue. Independent calls run at the same time.
