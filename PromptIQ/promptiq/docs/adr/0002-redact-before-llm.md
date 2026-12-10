# ADR 0002: Redact before any external LLM call

**Status:** accepted

**Decision:** The policy gate and redaction run first; the judge, extractor and
recommender only ever receive redacted text. Blocked prompts never reach an LLM.
