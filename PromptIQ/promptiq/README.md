# PromptIQ

**A context-aware NLP framework for enterprise prompt-quality evaluation, AI governance and resource optimization.**

PromptIQ evaluates employee interactions with approved AI tools. It scores prompt quality per task type, flags policy issues on their own track, judges response utility and tracks efficiency (cost per successful task), then suggests a better prompt.

## Design rules (non-negotiable)

1. **Policy is a gate, not a weight.** Policy findings never enter the quality score. Critical → block, high → human review.
2. **Redact before any external LLM call.** The policy gate and redaction run first; the judge only sees redacted text.
3. **Three separate scores:** Prompt Quality, Response Quality, Interaction Efficiency.
4. **Every score has evidence and a version** (`rubric_version`, `evaluator`, `model_id`).
5. **Missing data is reported as missing**, never estimated (e.g. token counts).

## Architecture

```
Interaction ─► Policy gate + redaction ─► Task-aware analysis ─► LLM judge ─► Recommend + rescore ─► Postgres / dashboard
               (sync, <1s)                (intent + slots)       (async worker, redacted text only)
                   └─► block / review on critical findings
```

See [`docs/architecture.md`](docs/architecture.md).

## Repository layout

```
promptiq/
├── backend/            FastAPI service (API, pipeline, engines, DB, workers)
│   ├── app/
│   │   ├── api/        HTTP routes (v1)
│   │   ├── core/       settings, logging, security
│   │   ├── db/         SQLAlchemy session + base
│   │   ├── models/     ORM tables
│   │   ├── schemas/    Pydantic request/response + judge schemas
│   │   ├── engines/    policy, intent, completeness, judge, recommender, efficiency, scoring
│   │   ├── pipeline/   orchestrator (fast path + full path)
│   │   ├── llm/        LiteLLM wrapper (provider-agnostic)
│   │   └── workers/    arq background jobs
│   ├── alembic/        migrations
│   └── tests/          unit + integration
├── config/             versioned YAML: policies, task templates, rubrics
├── ml/                 dataset, annotation, training, experiments (E1–E5)
├── frontend/           React + TypeScript + Vite UI
├── extension/          (phase 2) browser extension
├── gateway/            (phase 3) LiteLLM proxy config
├── docs/               architecture, scoring, privacy, research plan, ADRs
└── scripts/            dev helpers
```

## Quickstart

```bash
cp .env.example .env
docker compose up -d db redis           # Postgres + pgvector, Redis
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload           # http://localhost:8000/docs
pytest                                  # unit + integration tests
```

Optional NLP extras (Presidio, spaCy, SetFit): `pip install -e ".[nlp]"`.

Frontend:

```bash
cd frontend && npm install && npm run dev   # http://localhost:5173
```

Or everything at once: `docker compose up --build`.

## Try it

```bash
curl -X POST localhost:8000/api/v1/evaluate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Write an email about the project."}'
```

## Roadmap

| Phase | Deliverable |
|---|---|
| 1 | Rubric, task templates, policies, gold dataset (`ml/`) |
| 2 | Fast path: policy gate, intent, slot completeness |
| 3 | LLM judge, recommender, independent rescoring |
| 4 | Dashboards, auth, RBAC |
| 5 | Experiments E1–E5 (`ml/experiments/`) |
| 6 | LiteLLM gateway integration (`gateway/`) |
