from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Slot:
    name: str
    required: bool
    description: str
    cues: tuple[str, ...]


@dataclass(frozen=True)
class TaskTemplate:
    name: str
    description: str
    intent_cues: tuple[str, ...]
    slots: tuple[Slot, ...]


class TemplateStore:
    def __init__(self, path: Path) -> None:
        cfg = yaml.safe_load(Path(path).read_text())
        self.version: int = cfg["version"]
        self.fallback: str = cfg["fallback_task"]
        self.tasks: dict[str, TaskTemplate] = {
            name: TaskTemplate(
                name=name,
                description=t["description"],
                intent_cues=tuple(t["intent_cues"]),
                slots=tuple(Slot(s["name"], s["required"], s["description"], tuple(s["cues"]))
                            for s in t["slots"]),
            )
            for name, t in cfg["tasks"].items()
        }

    def get(self, task: str) -> TaskTemplate:
        return self.tasks.get(task, self.tasks[self.fallback])
