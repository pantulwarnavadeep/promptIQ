"""Interaction efficiency. Uses provider-reported usage only; None when missing."""
from dataclasses import dataclass


@dataclass
class SessionUsage:
    cost_usd: float | None
    input_tokens: int | None
    output_tokens: int | None
    iterations: int
    task_success: bool | None


def cost_per_successful_task(sessions: list[SessionUsage]) -> float | None:
    costs = [s.cost_usd for s in sessions]
    if any(c is None for c in costs):
        return None  # never estimate
    successes = sum(1 for s in sessions if s.task_success)
    return round(sum(costs) / successes, 6) if successes else None


def avg_iterations(sessions: list[SessionUsage]) -> float | None:
    return round(sum(s.iterations for s in sessions) / len(sessions), 2) if sessions else None
