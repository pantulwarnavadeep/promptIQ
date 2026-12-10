from pathlib import Path

import yaml

from app.engines.policy.pii import PresidioDetector
from app.engines.policy.rules import Rule
from app.engines.policy.severity import ORDER, decide
from app.schemas.evaluation import Finding, PolicyResult


class PolicyEngine:
    """Layer 1 (rules + PII). Layer 2/3 (safety model, policy-doc RAG) plug in via `extra`."""

    def __init__(self, path: Path, use_presidio: bool = True) -> None:
        cfg = yaml.safe_load(Path(path).read_text())
        self.version: int = cfg["version"]
        self.rules = [Rule(**r) for r in cfg["rules"]]
        red = cfg.get("redaction", {})
        self.redact_enabled: bool = red.get("enabled", True)
        self.placeholder: str = red.get("placeholder", "[REDACTED:{category}]")
        self.presidio = PresidioDetector() if use_presidio else None
        self.extra: list = []  # objects with .check(text) -> list[Finding]

    def check(self, text: str) -> PolicyResult:
        findings: list[Finding] = []
        for rule in self.rules:
            findings += rule.check(text)
        if self.presidio:
            findings += self.presidio.check(text)
        for det in self.extra:
            findings += det.check(text)
        findings = _dedupe(findings)
        return PolicyResult(decision=decide(findings), findings=findings,
                            policy_version=self.version)

    def redact(self, text: str, findings: list[Finding]) -> str:
        if not self.redact_enabled:
            return text
        # Redact concrete sensitive values (regex/PII hits), not policy keywords.
        spans = sorted(((f.start, f.end, f.category) for f in findings
                        if f.start is not None and f.detector in ("regex", "presidio")),
                       key=lambda x: (x[0], -x[1]))
        merged: list[list] = []
        for start, end, cat in spans:  # merge overlapping spans
            if merged and start < merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end, cat])
        for start, end, cat in reversed(merged):
            text = text[:start] + self.placeholder.format(category=cat) + text[end:]
        return text


def _dedupe(findings: list[Finding]) -> list[Finding]:
    """Drop a span finding contained inside an equal-or-more-severe one
    (e.g. a 'phone number' match inside an API key)."""
    def contained(f: Finding, g: Finding) -> bool:
        return (f is not g and None not in (f.start, f.end, g.start, g.end)
                and g.start <= f.start and f.end <= g.end
                and ORDER[g.severity] >= ORDER[f.severity]
                and (g.start, g.end, g.rule_id) != (f.start, f.end, f.rule_id))
    return [f for f in findings if not any(contained(f, g) for g in findings)]
