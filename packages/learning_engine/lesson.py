"""Immutable snapshots of practice inputs and their verified binary search trace."""
from dataclasses import dataclass
from hashlib import sha256
import json

from .binary import Step, trace


@dataclass(frozen=True)
class LessonInputs:
    values: tuple[int, ...]
    target: int


@dataclass(frozen=True)
class LessonStep(Step):
    step_id: str


@dataclass(frozen=True)
class LessonSpec:
    revision_id: str
    objective: str
    inputs: LessonInputs
    steps: tuple[LessonStep, ...]

    @classmethod
    def from_practice(cls, values: list[int], target: int) -> "LessonSpec":
        inputs = LessonInputs(tuple(values), target)
        events = trace(inputs.values, inputs.target)
        objective = "Use the midpoint comparison to choose the next binary search interval or identify a match."
        # Include the verified trace so a change in oracle behavior changes identity.
        content = ["binary-search-v1", objective, inputs.values, target,
                   [[s.index, s.lo, s.hi, s.mid, s.expected] for s in events]]
        revision_id = sha256(json.dumps(content, separators=(",", ":")).encode()).hexdigest()
        steps = tuple(
            LessonStep(s.index, s.lo, s.hi, s.mid, s.expected, f"{revision_id}/{s.index}")
            for s in events
        )
        return cls(revision_id, objective, inputs, steps)
