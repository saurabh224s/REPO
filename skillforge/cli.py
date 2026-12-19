"""Command-line interface for SkillForge."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import Skill, SkillEngine, SkillStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Explore persistent, reusable AI-agent skills.")
    parser.add_argument("--store", default=".skillforge/skills.json", help="Path to the local JSON skill memory.")
    commands = parser.add_subparsers(dest="command", required=True)

    run = commands.add_parser("run", help="Run a task using a retrieved skill.")
    run.add_argument("task", help='Task text; optionally use "intent :: text to process".')

    teach = commands.add_parser("teach", help="Add a skill using one of the safe built-in actions.")
    teach.add_argument("--id", required=True)
    teach.add_argument("--name", required=True)
    teach.add_argument("--description", required=True)
    teach.add_argument("--triggers", required=True, help="Comma-separated trigger phrases.")
    teach.add_argument("--action", required=True, choices=["word_count", "extract_keywords", "extractive_summary"])

    commands.add_parser("list", help="List saved skills and usage statistics.")
    commands.add_parser("demo", help="Run three sample tasks and persist their outcomes.")
    commands.add_parser("evaluate", help="Evaluate skill routing on a tiny built-in task set.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    store = SkillStore(Path(args.store))
    engine = SkillEngine(store)

    if args.command == "run":
        result = engine.run(args.task)
        print(json.dumps(result, indent=2))
    elif args.command == "teach":
        store.add(Skill(
            id=args.id, name=args.name, description=args.description,
            triggers=[part.strip() for part in args.triggers.split(",") if part.strip()],
            action=args.action, procedure=["Match the task to this skill.", "Run its allowlisted action.", "Persist the outcome."],
        ))
        print(f"Saved skill '{args.id}' to {store.path}")
    elif args.command == "list":
        for skill in store.skills:
            print(f"- {skill.id}: {skill.name} | action={skill.action} | uses={skill.uses} | success={skill.success_rate:.0%}")
    elif args.command == "demo":
        samples = [
            "count words :: Persistent memory lets an agent reuse useful procedures across separate tasks.",
            "extract keywords :: Persistent memory lets an agent reuse useful procedures across separate tasks.",
            "summarize :: Skill acquisition turns successful problem-solving procedures into reusable capabilities. A memory store helps an agent apply earlier experience to related future tasks.",
        ]
        for sample in samples:
            print(json.dumps(engine.run(sample), indent=2))
        print(f"\nSkill memory saved to: {store.path}")
    elif args.command == "evaluate":
        cases = [
            ("count words", "count-text"),
            ("extract keywords", "find-keywords"),
            ("make a summary", "quick-summary"),
        ]
        outcomes = [engine.run(task) for task, _ in cases]
        correct = sum(result.get("skill_id") == expected for result, (_, expected) in zip(outcomes, cases))
        print(json.dumps({
            "cases": len(cases), "correct_routes": correct,
            "routing_accuracy": round(correct / len(cases), 3),
            "note": "Toy routing check only; not comparable to SciSkillBench or the paper's results.",
        }, indent=2))


if __name__ == "__main__":
    main()
