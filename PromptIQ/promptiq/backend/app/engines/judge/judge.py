from pathlib import Path

from app.schemas.judge import JudgeOutput

PROMPT_DIR = Path(__file__).parent / "prompts"


class LLMJudge:
    """Rubric-based judge. Input MUST already be redacted by the policy gate."""

    def __init__(self, llm, model: str, prompt_version: str = "judge_v1") -> None:
        self.llm, self.model = llm, model
        self.prompt_version = prompt_version
        self.template = (PROMPT_DIR / f"{prompt_version}.md").read_text()

    async def evaluate(self, redacted_prompt: str, task: str, missing_hint: list[str],
                       redacted_response: str | None = None) -> JudgeOutput:
        prompt = self.template.format(
            task=task,
            missing_hint=", ".join(missing_hint) or "none",
            prompt=redacted_prompt,
            response=redacted_response or "(not provided)",
        )
        return await self.llm.structured(self.model, prompt, JudgeOutput)
