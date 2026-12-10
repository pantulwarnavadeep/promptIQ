# ADR 0001: Policy is a gate, not a weighted dimension

**Status:** accepted

**Context:** The blueprint weighted policy compliance at 15% of the overall score, so a
well-written but non-compliant prompt could still score highly.

**Decision:** Policy findings are reported separately with a deterministic severity
decision. They never enter the Prompt Quality score.

**Consequences:** Rubric weights renormalized over 5 prompt dimensions. UI shows the
policy banner independently of the score.
