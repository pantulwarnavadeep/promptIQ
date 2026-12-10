"""Provider-agnostic LLM client (LiteLLM) with schema-validated JSON output."""
import json
import logging
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from app.core.config import settings

log = logging.getLogger(__name__)
T = TypeVar("T", bound=BaseModel)


class LLMClient:
    def __init__(self, temperature: float | None = None, retries: int = 2) -> None:
        self.temperature = settings.llm_temperature if temperature is None else temperature
        self.retries = retries

    async def structured(self, model: str, prompt: str, schema: type[T]) -> T:
        import litellm

        sys_msg = ("Respond with a single JSON object matching this JSON schema:\n"
                   + json.dumps(schema.model_json_schema()))
        messages = [{"role": "system", "content": sys_msg}, {"role": "user", "content": prompt}]
        last_err: Exception | None = None
        for attempt in range(self.retries + 1):
            resp = await litellm.acompletion(
                model=model, messages=messages, temperature=self.temperature,
                response_format={"type": "json_object"}, timeout=settings.llm_timeout_s)
            text = resp.choices[0].message.content
            try:
                return schema.model_validate_json(_strip_fences(text))
            except ValidationError as e:
                last_err = e
                log.warning("Schema validation failed (attempt %d)", attempt + 1)
                messages += [{"role": "assistant", "content": text},
                             {"role": "user", "content": f"Invalid JSON for schema: {e}. Fix it."}]
        raise RuntimeError(f"LLM output failed validation: {last_err}")


def _strip_fences(text: str) -> str:
    t = text.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[1].rsplit("```", 1)[0]
    return t
