"""Task-intent classification.

KeywordIntentClassifier = baseline (experiment E1/E2).
SetFitIntentClassifier  = trained model from ml/src/train_intent_setfit.py.
"""
import logging
import re
from pathlib import Path

from app.engines.templates import TemplateStore
from app.schemas.evaluation import IntentResult

log = logging.getLogger(__name__)


class KeywordIntentClassifier:
    name = "keyword"

    def __init__(self, store: TemplateStore) -> None:
        self.store = store

    def predict(self, text: str) -> IntentResult:
        low = text.lower()
        scores = {
            task: sum(1 for c in t.intent_cues if re.search(r"\b" + re.escape(c), low))
            for task, t in self.store.tasks.items()
        }
        best = max(scores, key=scores.get)
        total = sum(scores.values())
        if total == 0:
            return IntentResult(task=self.store.fallback, confidence=0.0, evaluator=self.name)
        return IntentResult(task=best, confidence=round(scores[best] / total, 3),
                            evaluator=self.name)


class SetFitIntentClassifier:
    name = "setfit"

    def __init__(self, model_dir: Path) -> None:
        from setfit import SetFitModel  # optional dependency
        self.model = SetFitModel.from_pretrained(str(model_dir))

    def predict(self, text: str) -> IntentResult:
        probs = self.model.predict_proba([text])[0]
        idx = int(probs.argmax())
        label = self.model.labels[idx] if self.model.labels else str(idx)
        return IntentResult(task=label, confidence=float(probs[idx]), evaluator=self.name)


def build_intent_classifier(store: TemplateStore, model_dir: Path):
    if Path(model_dir).exists():
        try:
            return SetFitIntentClassifier(model_dir)
        except Exception as e:  # pragma: no cover
            log.warning("SetFit load failed (%s); using keyword baseline.", e)
    return KeywordIntentClassifier(store)
