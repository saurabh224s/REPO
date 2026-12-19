import json
import pytest
from pestolab.core import load_tasks, score_response

def test_loads_sample_tasks_and_scores_full_coverage():
    tasks = load_tasks("examples/pesto_tasks.json")
    task = next(item for item in tasks if item.id == "method-to-experiment")
    result = score_response(task, "Compare with a strong baseline. Include an ablation study, "
                          "held-out validation set, and confidence intervals.")
    assert result["score"] == 1.0
    assert all(row["passed"] for row in result["criteria"])

def test_missing_rubric_evidence_lowers_score():
    task = next(t for t in load_tasks("examples/pesto_tasks.json") if t.id == "method-to-experiment")
    result = score_response(task, "Use a baseline and held-out validation set.")
    assert 0.0 <= result["score"] < 1.0
    assert any(not row["passed"] for row in result["criteria"])

def test_matching_is_case_insensitive_and_phrase_aware():
    task = next(t for t in load_tasks("examples/pesto_tasks.json") if t.id == "method-to-experiment")
    result = score_response(task, "BASELINE; ABLATION STUDY; HELD-OUT VALIDATION SET; CONFIDENCE INTERVALS.")
    assert result["score"] == 1.0

def test_empty_response_is_rejected():
    task = load_tasks("examples/pesto_tasks.json")[0]
    with pytest.raises(ValueError, match="must not be empty"):
        score_response(task, "  ")

def test_duplicate_task_ids_are_rejected(tmp_path):
    original = json.loads(open("examples/pesto_tasks.json", encoding="utf-8").read())
    original["tasks"].append(original["tasks"][0])
    path = tmp_path / "duplicates.json"
    path.write_text(json.dumps(original), encoding="utf-8")
    with pytest.raises(ValueError, match="unique"):
        load_tasks(path)

def test_non_positive_weights_are_rejected(tmp_path):
    data = {"tasks": [{"id": "x", "stage": "idea", "title": "x", "context": "x", "prompt": "x",
            "criteria": [{"id": "c", "description": "c", "required_terms": ["test"], "weight": 0}]}]}
    path = tmp_path / "invalid.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="positive"):
        load_tasks(path)
