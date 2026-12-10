"""Slot extraction: which task requirements are present in the prompt.

HeuristicSlotExtractor = cue-based baseline (fast, explainable, weak).
LLMSlotExtractor       = structured-output extraction (stronger; async path).
"""
import re

from app.engines.templates import TaskTemplate
from app.schemas.evaluation import SlotResult


class HeuristicSlotExtractor:
    name = "heuristic"

    def extract(self, text: str, template: TaskTemplate) -> list[SlotResult]:
        low = text.lower()
        out = []
        for slot in template.slots:
            hit = next((c for c in slot.cues if c.lower() in low), None)
            out.append(SlotResult(name=slot.name, required=slot.required, present=hit is not None,
                                  confidence=0.6 if hit else 0.5,
                                  evidence=_snippet(text, hit) if hit else None))
        return out


def _snippet(text: str, cue: str, width: int = 30) -> str:
    m = re.search(re.escape(cue), text, re.IGNORECASE)
    if not m:
        return cue
    s, e = max(0, m.start() - width), min(len(text), m.end() + width)
    return text[s:e].strip()


class LLMSlotExtractor:
    name = "llm"

    def __init__(self, llm, model: str) -> None:
        self.llm, self.model = llm, model

    async def extract(self, text: str, template: TaskTemplate) -> list[SlotResult]:
        from pydantic import BaseModel

        class _Slot(BaseModel):
            name: str
            present: bool
            confidence: float
            evidence: str | None = None

        class _Out(BaseModel):
            slots: list[_Slot]

        spec = "\n".join(f"- {s.name}: {s.description}" for s in template.slots)
        prompt = (f"Task type: {template.name}.\nFor each requirement below, decide whether the "
                  f"PROMPT explicitly provides it. Quote evidence verbatim. Do not infer.\n"
                  f"Requirements:\n{spec}\n\nPROMPT:\n<<<{text}>>>")
        out = await self.llm.structured(self.model, prompt, _Out)
        req = {s.name: s.required for s in template.slots}
        return [SlotResult(name=s.name, required=req.get(s.name, False), present=s.present,
                           confidence=s.confidence, evidence=s.evidence)
                for s in out.slots if s.name in req]
