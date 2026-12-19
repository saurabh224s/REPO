"""Command-line interface for the PESTO-inspired teaching lab."""
from __future__ import annotations
import argparse
import json
from .core import load_tasks, score_response

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Explore focused research tasks and criterion-level rubrics.")
    commands = parser.add_subparsers(dest="command", required=True)
    demo = commands.add_parser("demo", help="Score an illustrative response.")
    demo.add_argument("--tasks", default="examples/pesto_tasks.json")
    evaluate = commands.add_parser("evaluate", help="Score a response against one task's rubric.")
    evaluate.add_argument("--tasks", default="examples/pesto_tasks.json")
    evaluate.add_argument("--task-id", required=True)
    evaluate.add_argument("--response", required=True)
    show = commands.add_parser("show", help="Print a task prompt and rubric.")
    show.add_argument("--tasks", default="examples/pesto_tasks.json")
    show.add_argument("--task-id", required=True)
    return parser

def main() -> None:
    args = build_parser().parse_args()
    tasks = load_tasks(args.tasks)
    by_id = {task.id: task for task in tasks}
    if args.command == "demo":
        task = by_id["method-to-experiment"]
        response = ("Compare the proposed method with a strong baseline. Use an ablation study "
                    "to isolate components, a held-out validation set, and report confidence intervals.")
        print(json.dumps(score_response(task, response), indent=2))
        return
    if args.task_id not in by_id:
        raise SystemExit(f"Unknown task id: {args.task_id}. Available: {', '.join(by_id)}")
    task = by_id[args.task_id]
    if args.command == "show":
        result = {"id": task.id, "stage": task.stage, "title": task.title,
                  "context": task.context, "prompt": task.prompt,
                  "criteria": [{"id": c.id, "description": c.description,
                                "required_terms": list(c.required_terms), "weight": c.weight}
                               for c in task.criteria]}
    else:
        result = score_response(task, args.response)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
