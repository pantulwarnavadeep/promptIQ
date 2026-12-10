import os

os.environ.setdefault("PERSIST_RESULTS", "false")
os.environ.setdefault("APP_ENV", "dev")

import pytest  # noqa: E402

from app.pipeline.orchestrator import Orchestrator  # noqa: E402


@pytest.fixture(scope="session")
def orch() -> Orchestrator:
    return Orchestrator(use_presidio=False)
