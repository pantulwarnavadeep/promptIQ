"""LiteLLM callback that forwards interactions + usage to PromptIQ."""
import os

import httpx
from litellm.integrations.custom_logger import CustomLogger

PROMPTIQ_URL = os.getenv("PROMPTIQ_URL", "http://localhost:8000/api/v1/evaluate")


class PromptIQHandler(CustomLogger):
    async def async_log_success_event(self, kwargs, response_obj, start_time, end_time):
        msgs = kwargs.get("messages", [])
        prompt = next((m["content"] for m in reversed(msgs) if m["role"] == "user"), "")
        usage = getattr(response_obj, "usage", None)
        payload = {
            "prompt": prompt if isinstance(prompt, str) else str(prompt),
            "response": response_obj.choices[0].message.content,
            "usage": {
                "model_id": kwargs.get("model"),
                "input_tokens": getattr(usage, "prompt_tokens", None),
                "output_tokens": getattr(usage, "completion_tokens", None),
                "cost_usd": kwargs.get("response_cost"),
                "latency_ms": int((end_time - start_time).total_seconds() * 1000),
            },
        }
        async with httpx.AsyncClient(timeout=10) as c:
            await c.post(PROMPTIQ_URL, json=payload)


promptiq_handler = PromptIQHandler()
