---
name: privacy-and-compliance
roles: devops-security, specialist, product-manager
use-when: personal data, privacy law (GDPR, US states) or a customer asking for SOC 2
learned-from: alirezarezvani/claude-skills@40b19f3
updated: 2026-12-28
---

Not legal advice. Laws change and depend on where users live: check the official text, and use a lawyer before launch, after a leak, or for health, children's or money data.
## Data map: do this first
One row for each kind of personal data: what | whose | why | legal reason | where kept | who else gets it | which country | deleted when.
- Can't say why? Don't collect it.
- Include logs, backups, analytics, support mail and AI tools. They are what people forget.
## Which rules may apply
People in the EU or UK: GDPR. US: state laws such as California's, often only above a size limit. Health: HIPAA (see `library/healthcare-apps.md`). Children under 13 in the US: COPPA. Cards: let the payment company handle them.
## GDPR essentials
- One legal reason per purpose, chosen before collecting. Consent must be free, specific and as easy to withdraw as to give.
- People can ask to see, correct, move or delete their data. Answer within one month; cover backups and outside services.
- Written contract with every company that handles data for us. Extra steps for data leaving the EU.
- Risky use (health, tracking, large scale, decisions by AI): a written risk assessment first.
- Leak: write down every one. Tell the authority within 72 hours of knowing unless a risk to people is unlikely, and tell the people if the risk is high.
- No tracking cookies before a yes.
## A customer asks for SOC 2
It is an outside auditor's report, and it costs money. Type 1 is one day; Type 2 shows controls worked for months. First ask if a filled-in security questionnaire is enough.
Start now, for free: two-step login, access list checked every quarter, changes reviewed, backups tested, incidents logged, people removed the day they leave. Keep dated proof as you go. A missed quarter can't be made up later.
## Never
Claim "GDPR compliant" or "SOC 2 certified" without proof. Copy another site's privacy policy. Use real people's data in tests.
## Check
The privacy page says exactly what the data map says, and a test deletion really removes everything.
