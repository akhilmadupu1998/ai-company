---
name: customer-support
roles: sales-support
use-when: Answering customers, sorting requests, writing help pages
learned-from: anthropics/knowledge-work-plugins@cda82fc
updated: 2026-12-28
---

## Sort
Read the whole thread first. Label by cause, not symptom.
| Level | Means | First reply |
|---|---|---|
| 1 | Down, lost data, security | Within the hour |
| 2 | Main task broken, no way around | Same day |
| 3 | Broken with a way around | 1 business day |
| 4 | Question, cosmetic | 2 business days |
Before passing it on, look for a duplicate or known issue and link to it. Raise it if several people report it or the way around fails. Security goes straight to devops-security. These are targets; promise only what we can keep.
## Reply
1. Show you understood, in one line. 2. The answer. 3. What happens next, who, by what date. 4. Short close.
- While a level 1 or 2 problem is open, say when the next update comes and send it even with nothing new.
- Exact dates, not "soon". Own our mistakes without excuses. Never blame the customer or promise a feature.
- Don't ask for passwords or card numbers. Check it is really the account owner before changing or sharing anything.
- Refunds, legal threats and press: Owner decides. Sending needs a yes.
## Pass to developers
Steps from a clean start, exact input, device, how often, logs with personal details removed, who is affected, what you ruled out.
## Help page
Title in the customer's words, including the exact error text. Steps start with a verb and say what they should see. Third time the same question comes up: write the page, or fix the product.
## Weekly
Top 5 causes with counts to product-manager.
