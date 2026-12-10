from app.schemas.judge import Recommendation

_INSTR = """Rewrite the user's prompt so it covers the missing requirements.
Rules:
- Do NOT invent facts, names, numbers or data. Where information is missing, insert a
  placeholder like [TARGET AUDIENCE] and list it in `placeholders`.
- Keep the user's intent and any facts they gave.
- Be concise; do not pad.

Task type: {task}
Missing requirements: {missing}

<PROMPT>
{prompt}
</PROMPT>"""


class Recommender:
    """Generates a revised prompt. Rescoring must use a DIFFERENT model (self-preference bias)."""

    def __init__(self, llm, model: str) -> None:
        self.llm, self.model = llm, model

    async def recommend(self, redacted_prompt: str, task: str, missing: list[str]) -> Recommendation:
        msg = _INSTR.format(task=task, missing=", ".join(missing) or "none",
                            prompt=redacted_prompt)
        return await self.llm.structured(self.model, msg, Recommendation)
