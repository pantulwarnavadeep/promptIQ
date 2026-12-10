from functools import lru_cache

from app.core.config import settings
from app.engines.completeness.scorer import completeness, output_constraints
from app.engines.completeness.slot_extractor import HeuristicSlotExtractor
from app.engines.intent.classifier import build_intent_classifier
from app.engines.policy.engine import PolicyEngine
from app.engines.scoring.aggregate import Rubric, prompt_quality
from app.engines.templates import TemplateStore
from app.schemas.evaluation import EvaluateRequest, FastEvaluation


class Orchestrator:
    """Fast path order matters: policy + redaction FIRST, then analysis on redacted text."""

    def __init__(self, use_presidio: bool = True) -> None:
        self.policy = PolicyEngine(settings.policy_path, use_presidio=use_presidio)
        self.templates = TemplateStore(settings.task_templates_path)
        self.rubric = Rubric(settings.rubric_path)
        self.intent = build_intent_classifier(self.templates, settings.intent_model_dir)
        self.slots = HeuristicSlotExtractor()

    def evaluate_fast(self, req: EvaluateRequest) -> FastEvaluation:
        pol = self.policy.check(req.prompt)
        redacted = self.policy.redact(req.prompt, pol.findings)

        if pol.decision == "block":
            return FastEvaluation(policy=pol, intent=None, slots=[], missing_requirements=[],
                                  prompt_quality=None, redacted_prompt=redacted)

        intent = self.intent.predict(redacted)
        template = self.templates.get(intent.task)
        slots = self.slots.extract(redacted, template)
        comp, missing = completeness(slots, self.slots.name)
        cons = output_constraints(slots, self.slots.name)
        pq = prompt_quality([comp, cons], self.rubric)  # judge adds the remaining dims later

        return FastEvaluation(policy=pol, intent=intent, slots=slots,
                              missing_requirements=missing, prompt_quality=pq,
                              redacted_prompt=redacted)


@lru_cache
def get_orchestrator() -> Orchestrator:
    return Orchestrator()
