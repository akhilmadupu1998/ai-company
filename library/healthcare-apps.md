---
name: healthcare-apps
roles: specialist, devops-security
use-when: health apps and patient data
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

A clinician must approve every medical rule, dose limit and alert before real use, and a lawyer the privacy setup. Never use real patient data in tests or with AI tools.
## Clinical Decision Support
- Keep decision support pure with zero side effects so every rule is testable.
- Check drug interactions bidirectionally (A with B and B with A) and flag allergy cross-reactivity as critical.
- Block weight-based (mg/kg) dosing when patient weight is missing or zero; never pass by default.
- Validate doses against weight, age, renal function (eGFR), and absolute maximums; match NEWS2 (0-20) to published tables.
- Show critical alerts as red non-dismissable modals requiring a logged override reason; never use auto-dismissing toasts.
- Surface engine errors loudly; never silently catch exceptions in drug or dose checks.
## Encounter Workflows and UI
- Build encounters as a single vertical scroll with a sticky header showing allergies and active medications; avoid tab switching.
- Trigger non-dismissable alerts for template red flags and abnormal vitals or lab values.
- Lock signed encounters against edits; allow changes only as linked addendum records in the patient timeline.
- Generate prescription PDFs with demographics, allergies, diagnosis, generic and brand drug names, dose, route, frequency, duration, and signature block.
- Meet healthcare accessibility minimums: 4.5:1 contrast, 44x44px touch targets, keyboard navigation, and text or icons alongside color.
## Patient Data and Access Control
- Classify PHI (identifiers plus health data) and PII (staff or financial data) and tag columns in the database schema.
- Enforce Row-Level Security scoped to the user's assigned `facility_id` so staff cannot read other facilities.
- Make the audit log insert-only (block updates and deletes) and record user, patient, action, resource, timestamp, IP, and session.
- Never put PHI in error messages, `console.log`, URLs, `localStorage`, `sessionStorage`, or client `service_role` keys; log opaque UUIDs only.
## HIPAA and Third-Party Boundaries
- Limit every query and view to the minimum necessary PHI for the user's role.
- Block third-party SaaS, analytics, crash reporters, and LLM prompts from receiving PHI by default until a BAA is verified.
- Strip or redact identifiers from support transcripts and telemetry events before they leave the core boundary.
## Safety Gates and Testing
- Keep separate test groups for decision support, patient-data exposure and data integrity; run them on every change and stop at the first failure.
- Require 100% pass on CDSS accuracy, PHI exposure, and data integrity; a single failure blocks deployment.
- Test HL7 and FHIR connections against the real rules engine, never a mock. Explain every failure before release.
## Check before done
- Decision support, patient-data and data integrity tests all pass, with no missed alerts.
- Critical alerts and template red flags block progress until acknowledged or overridden with a logged reason.
- No PHI appears in logs, URLs, error responses, browser storage, or unapproved third-party prompts.
- RLS, insert-only audit trails, and signed-encounter addendum locking are verified.
