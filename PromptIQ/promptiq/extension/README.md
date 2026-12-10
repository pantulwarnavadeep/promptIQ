# Browser extension (phase 2)

Build only after the standalone evaluator is validated.

- Framework: WXT or Plasmo (Manifest V3)
- One site adapter per platform under `src/adapters/` so selector breakage stays isolated
- Capture only prompt/response text on approved sites; never full pages or other tabs
- Show an always-visible indicator when capture is active (employee notice)
