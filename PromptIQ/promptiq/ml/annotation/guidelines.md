# Annotation guidelines (v1)

1. Score what is written, not what the author probably meant.
2. Slot present = the information is explicitly stated (a quoted span exists).
3. Use the 0–100 anchors: 0 absent, 25 hinted, 50 partial, 75 mostly, 100 complete.
4. Policy is labelled independently of quality; a well-written prompt can be critical.
5. When unsure, flag `needs_adjudication: true` instead of guessing.

Process: 20% of items double-annotated → weighted Cohen's kappa (`src/agreement.py`) →
adjudicate disagreements → update these guidelines → bump version.
