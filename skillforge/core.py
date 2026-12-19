"""A small, deterministic demonstration of persistent skill acquisition.

This is an educational adaptation inspired by CASCADE, not a reproduction of
its multi-agent framework or reported benchmark results.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

STOPWORDS = {
    "the", "and", "for", "are", "with", "that", "this", "from", "was",
    "were", "have", "has", "into", "about", "your", "you", "what", "when",
    "where", "which", "while", "their", "there", "then", "than", "been",
    "will", "would", "could", "should", "how", "why", "its", "our", "but",
    "not", "can", "use", "using", "via", "all", "any", "each", "more",
}


def tokenize(text: str) -> list[str]:
    """Return lowercase alphanumeric tokens."""
    return re.findall(r"[a-z0-9]+", text.lower())


def word_count(text: str) -> dict[str, int]:
    return {"words": len(tokenize(text)), "characters": len(text)}


def extract_keywords(text: str, limit: int = 6) -> dict[str, list[str]]:
    words = [w for w in tokenize(text) if len(w) > 2 and w not in STOPWORDS]
    counts = Counter(words)
    return {"keywords": [word for word, _ in counts.most_common(limit)]}


def extractive_summary(text: str, limit: int = 3) -> dict[str, str]:
    """Transparent baseline: return the first few non-empty sentences."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    if not sentences:
        return {"summary": "No text was supplied."}
    return {"summary": " ".join(sentences[:limit])}


ACTIONS = {
    "word_count": word_count,
    "extract_keywords": extract_keywords,
    "extractive_summary": extractive_summary,
}


@dataclass
class Skill:
    id: str
    name: str
    description: str
    triggers: list[str]
    action: str
    procedure: list[str]
    uses: int = 0
    successes: int = 0
    failures: int = 0

    @property
    def success_rate(self) -> float:
        attempts = self.successes + self.failures
        return self.successes / attempts if attempts else 0.0


DEFAULT_SKILLS = [
    Skill(
        id="count-text", name="Count words and characters",
        description="Count the words and characters in a text.",
        triggers=["count", "words", "characters", "length"],
        action="word_count",
        procedure=["Normalize the supplied text into tokens.", "Count tokens and characters.", "Return both counts."],
    ),
    Skill(
        id="find-keywords", name="Extract important keywords",
        description="Find frequent, informative terms in a text.",
        triggers=["keywords", "key terms", "important words", "topics"],
        action="extract_keywords",
        procedure=["Tokenize the text.", "Remove common stopwords.", "Return the most frequent remaining terms."],
    ),
    Skill(
        id="quick-summary", name="Create a quick extractive summary",
        description="Create a simple summary by selecting leading sentences.",
        triggers=["summarize", "summary", "brief", "overview"],
        action="extractive_summary",
        procedure=["Split text into sentences.", "Select the first few sentences.", "Return them as a transparent baseline summary."],
    ),
]


class SkillStore:
    """JSON-backed memory for reusable skill descriptions and outcomes."""

    def __init__(self, path: str | Path = ".skillforge/skills.json"):
        self.path = Path(path)
        self.skills: list[Skill] = []
        self.load()

    def load(self) -> None:
        if not self.path.exists():
            self.skills = [Skill(**asdict(skill)) for skill in DEFAULT_SKILLS]
            self.save()
            return
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        self.skills = [Skill(**item) for item in raw.get("skills", [])]

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"schema_version": 1, "skills": [asdict(skill) for skill in self.skills]}
        temporary = self.path.with_suffix(self.path.suffix + ".tmp")
        temporary.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        temporary.replace(self.path)

    def add(self, skill: Skill) -> None:
        if skill.action not in ACTIONS:
            raise ValueError(f"Unsupported action: {skill.action}. Allowed: {', '.join(sorted(ACTIONS))}")
        if any(existing.id == skill.id for existing in self.skills):
            raise ValueError(f"A skill with id '{skill.id}' already exists.")
        if not skill.triggers:
            raise ValueError("A skill must have at least one trigger phrase.")
        self.skills.append(skill)
        self.save()

    def record_outcome(self, skill_id: str, success: bool) -> None:
        for skill in self.skills:
            if skill.id == skill_id:
                skill.uses += 1
                if success:
                    skill.successes += 1
                else:
                    skill.failures += 1
                self.save()
                return
        raise KeyError(f"Unknown skill id: {skill_id}")


class SkillEngine:
    """Select a reusable skill, execute an allowlisted action, and persist feedback."""

    def __init__(self, store: SkillStore):
        self.store = store

    @staticmethod
    def _match_score(task: str, skill: Skill) -> float:
        query_terms = {word for word in tokenize(task) if len(word) > 2 and word not in STOPWORDS}
        trigger_terms = {word for word in tokenize(" ".join([skill.name, skill.description, *skill.triggers])) if len(word) > 2 and word not in STOPWORDS}
        if not query_terms or not trigger_terms:
            return 0.0
        overlap = len(query_terms & trigger_terms)
        return overlap / len(query_terms)

    def select(self, task: str) -> tuple[Skill | None, float]:
        ranked = [(self._match_score(task, skill), skill) for skill in self.store.skills]
        if not ranked:
            return None, 0.0
        score, skill = max(ranked, key=lambda item: (item[0], item[1].success_rate, item[1].uses))
        return (skill, score) if score > 0 else (None, 0.0)

    def run(self, task: str, text: str | None = None) -> dict[str, Any]:
        """Run a task. Use 'task :: text' to separate intent from input text."""
        if text is None and "::" in task:
            task, text = (part.strip() for part in task.split("::", 1))
        payload = text if text is not None else task
        skill, score = self.select(task)
        if skill is None:
            return {
                "ok": False, "message": "No matching skill found. Teach a skill or rephrase the task.",
                "skill_id": None, "match_score": 0.0, "result": None,
            }
        try:
            result = ACTIONS[skill.action](payload)
            self.store.record_outcome(skill.id, True)
            return {
                "ok": True, "skill_id": skill.id, "skill_name": skill.name,
                "action": skill.action, "match_score": round(score, 3), "result": result,
            }
        except Exception as exc:
            self.store.record_outcome(skill.id, False)
            return {
                "ok": False, "skill_id": skill.id, "skill_name": skill.name,
                "action": skill.action, "match_score": round(score, 3),
                "message": f"Skill execution failed: {exc}", "result": None,
            }
