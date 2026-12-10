from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_REPO = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "dev"
    log_level: str = "INFO"
    persist_results: bool = True

    database_url: str = "postgresql+psycopg://promptiq:promptiq@localhost:5432/promptiq"
    redis_url: str = "redis://localhost:6379/0"

    judge_model: str = "anthropic/claude-sonnet-4-5"
    rescore_model: str = "openai/gpt-4o-mini"
    recommender_model: str = "anthropic/claude-sonnet-4-5"
    llm_temperature: float = 0.0
    llm_timeout_s: int = 60

    policy_path: Path = _REPO / "config/policies/default.yaml"
    task_templates_path: Path = _REPO / "config/task_templates/tasks.yaml"
    rubric_path: Path = _REPO / "config/rubrics/rubric_v1.yaml"
    intent_model_dir: Path = _REPO / "ml/models/intent_setfit"

    jwt_secret: str = "change-me"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
