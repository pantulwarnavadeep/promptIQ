# Privacy & trust

- Explicit org authorization and employee notice before any capture.
- Raw prompts are not stored; only redacted text.
- No external LLM call before the policy gate and redaction.
- Manager views are aggregated (min group size k ≥ 5).
- All access to individual-level data is written to `audit_log`.
- Retention per org (`orgs.retention_days`), deletion job TODO.
- Appeal path for consequential policy flags (`policy_findings.review_status`).
- Never rank employees by raw token volume.
