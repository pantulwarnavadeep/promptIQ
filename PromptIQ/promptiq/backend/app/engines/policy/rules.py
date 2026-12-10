import re
from dataclasses import dataclass, field

from app.schemas.evaluation import Finding


@dataclass
class Rule:
    id: str
    category: str
    severity: str
    type: str          # regex | keyword
    message: str
    patterns: list[str]
    _compiled: list[re.Pattern] = field(default_factory=list, repr=False)

    def __post_init__(self) -> None:
        if self.type == "regex":
            self._compiled = [re.compile(p) for p in self.patterns]
        elif self.type == "keyword":
            self._compiled = [re.compile(r"(?i)\b" + re.escape(p) + r"\b") for p in self.patterns]
        else:
            raise ValueError(f"Unknown rule type {self.type} in {self.id}")

    def check(self, text: str) -> list[Finding]:
        out = []
        for pat in self._compiled:
            for m in pat.finditer(text):
                out.append(Finding(rule_id=self.id, category=self.category,
                                   severity=self.severity, detector=self.type,
                                   message=self.message, start=m.start(), end=m.end()))
        return out

    def public(self) -> dict:
        return {"id": self.id, "category": self.category, "severity": self.severity,
                "type": self.type, "message": self.message}
