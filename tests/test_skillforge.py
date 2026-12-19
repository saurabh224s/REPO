import json

import pytest

from skillforge.core import Skill, SkillEngine, SkillStore


def test_default_skills_are_created_and_persisted(tmp_path):
    path = tmp_path / "memory" / "skills.json"
    store = SkillStore(path)
    assert len(store.skills) >= 3
    assert path.exists()
    reloaded = SkillStore(path)
    assert [s.id for s in reloaded.skills] == [s.id for s in store.skills]


def test_word_count_skill_runs_and_records_success(tmp_path):
    store = SkillStore(tmp_path / "skills.json")
    result = SkillEngine(store).run("count words :: hello world from SkillForge")
    assert result["ok"] is True
    assert result["action"] == "word_count"
    assert result["result"]["words"] == 4
    assert store.skills[0].uses == 1
    assert store.skills[0].successes == 1


def test_skill_usage_survives_a_new_session(tmp_path):
    path = tmp_path / "skills.json"
    first = SkillStore(path)
    SkillEngine(first).run("extract keywords :: agents learn useful reusable skills")
    second = SkillStore(path)
    skill = next(s for s in second.skills if s.id == "find-keywords")
    assert skill.uses == 1
    assert skill.successes == 1


def test_unmatched_task_does_not_execute_any_skill(tmp_path):
    store = SkillStore(tmp_path / "skills.json")
    result = SkillEngine(store).run("navigate a spaceship")
    assert result["ok"] is False
    assert result["skill_id"] is None


def test_teach_rejects_unregistered_actions(tmp_path):
    store = SkillStore(tmp_path / "skills.json")
    skill = Skill("unsafe", "Unsafe", "Do unsafe things", ["unsafe"], "shell", [])
    with pytest.raises(ValueError, match="Unsupported action"):
        store.add(skill)


def test_teach_adds_a_safe_skill(tmp_path):
    store = SkillStore(tmp_path / "skills.json")
    store.add(Skill("custom-count", "Custom counter", "Count text length", ["mytokenmeter"], "word_count", ["Count."]))
    result = SkillEngine(store).run("mytokenmeter :: one two three")
    assert result["skill_id"] == "custom-count"
    assert result["result"]["words"] == 3


def test_memory_file_is_valid_json(tmp_path):
    path = tmp_path / "skills.json"
    SkillStore(path)
    payload = json.loads(path.read_text(encoding="utf-8"))
    assert payload["schema_version"] == 1
    assert "skills" in payload
