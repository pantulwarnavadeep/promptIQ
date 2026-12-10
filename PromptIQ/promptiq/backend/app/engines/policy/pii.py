"""Layer 1b: Presidio PII detection (optional dependency)."""
import logging

from app.schemas.evaluation import Finding

log = logging.getLogger(__name__)
_SEVERITY = {"CREDIT_CARD": "critical", "US_SSN": "critical", "IBAN_CODE": "critical",
             "IN_AADHAAR": "critical", "IN_PAN": "critical"}


class PresidioDetector:
    def __init__(self, threshold: float = 0.6) -> None:
        self.threshold = threshold
        try:
            from presidio_analyzer import AnalyzerEngine
            self._engine = AnalyzerEngine()
        except Exception:  # not installed or model missing
            log.info("Presidio unavailable; PII detection uses regex rules only.")
            self._engine = None

    @property
    def available(self) -> bool:
        return self._engine is not None

    def check(self, text: str) -> list[Finding]:
        if not self._engine:
            return []
        results = self._engine.analyze(text=text, language="en")
        return [
            Finding(rule_id=f"PII-{r.entity_type}", category="data_protection",
                    severity=_SEVERITY.get(r.entity_type, "high"), detector="presidio",
                    message=f"Detected {r.entity_type.lower().replace('_', ' ')}.",
                    start=r.start, end=r.end)
            for r in results if r.score >= self.threshold
        ]
