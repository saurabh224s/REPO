"""Transparent, offline rubric scoring for focused research-decision tasks.

Educational adaptation only: not the PESTO paper extraction or model-training system.
"""
from __future__ import annotations
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

@dataclass(frozen=True)
class RubricCriterion:
    id: str
    description: str
    required_terms: tuple[str, ...]
    weight: float = 1.0

@dataclass(frozen=True)
class ResearchTask:
    id: str
    stage: str
    title: str
    context: str
    prompt: str
    criteria: tuple[RubricCriterion, ...]

def _validate_task(raw: dict[str, Any]) -> ResearchTask:
    required = ("id", "stage", "title", "context", "prompt", "criteria")
    missing = [key for key in required if key not in raw]
    if missing:
        raise ValueError(f"Task is missing required fields: {', '.join(missing)}")
    if not isinstance(raw["criteria"], list) or not raw["criteria"]:
        raise ValueError(f"Task {raw['id']!r} must contain at least one criterion.")
    criteria = []
    for item in raw["criteria"]:
        terms = item.get("required_terms", [])
        weight = float(item.get("weight", 1.0))
        if not item.get("id") or not item.get("description"):
            raise ValueError("Each criterion needs an id and description.")
        if not terms or not all(isinstance(term, str) and term.strip() for term in terms):
            raise ValueError(f"Criterion {item.get('id')!r} needs non-empty required_terms.")
        if weight <= 0:
            raise ValueError("Criterion weights must be positive.")
        criteria.append(RubricCriterion(item["id"], item["description"],
                                        tuple(term.lower() for term in terms), weight))
    if len({criterion.id for criterion in criteria}) != len(criteria):
        raise ValueError(f"Task {raw['id']!r} contains duplicate criterion ids.")
    return ResearchTask(str(raw["id"]), str(raw["stage"]), str(raw["title"]),
                        str(raw["context"]), str(raw["prompt"]), tuple(criteria))

def load_tasks(path: str | Path) -> list[ResearchTask]:
    """Load and validate a JSON file containing a 'tasks' array."""
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("tasks"), list):
        raise ValueError("Task file must be a JSON object with a 'tasks' array.")
    tasks = [_validate_task(item) for item in payload["tasks"]]
    ids = [task.id for task in tasks]
    if len(ids) != len(set(ids)):
        raise ValueError("Task ids must be unique.")
    return tasks

def _contains_term(response: str, term: str) -> bool:
    escaped = re.escape(term.strip())
    return bool(re.search(r"(?<!\\w)" + escaped + r"(?!\\w)", response, flags=re.IGNORECASE))

def score_response(task: ResearchTask, response: str) -> dict[str, Any]:
    """Score required-term coverage; every term in a criterion must be present."""
    if not response.strip():
        raise ValueError("Response must not be empty.")
    rows, earned, total = [], 0.0, 0.0
    for criterion in task.criteria:
        matched = [term for term in criterion.required_terms if _contains_term(response, term)]
        missing = [term for term in criterion.required_terms if term not in matched]
        passed = not missing
        total += criterion.weight
        if passed:
            earned += criterion.weight
        rows.append({"criterion_id": criterion.id, "description": criterion.description,
                     "weight": criterion.weight, "passed": passed,
                     "matched_terms": matched, "missing_terms": missing})
    return {"task_id": task.id, "stage": task.stage,
            "earned_weight": round(earned, 4), "total_weight": round(total, 4),
            "score": round(earned / total, 4) if total else 0.0,
            "criteria": rows,
            "scoring_note": "Deterministic phrase coverage only; not semantic grading or a paper reproduction."}
