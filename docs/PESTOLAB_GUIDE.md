# PestoLab: Complete Click-by-Click Setup and Usage Guide

PestoLab is a tiny offline Python project inspired by the task-decomposition and rubric-scoring ideas in PESTO. It demonstrates the mechanics with manually authored examples and deterministic phrase matching. It is not an LLM, training system, or reproduction of the paper.

## 1. What you need

- A computer with Python 3.10 or newer.
- The repository downloaded or cloned.
- A terminal: Terminal on macOS/Linux, PowerShell or Command Prompt on Windows.
- No API key, GPU, network access or third-party Python package is required.

## 2. Open the repository

1. Open the repository page: https://github.com/saurabh224s/REPO
2. Click the green **Code** button.
3. Choose **Download ZIP**, or copy the HTTPS clone URL.
4. If using ZIP, extract it to a folder you can find easily.
5. Open that folder in your file manager.
6. Open a terminal in the extracted repository folder. In VS Code, use **File → Open Folder**, select the repository, then **Terminal → New Terminal**.

## 3. Create and activate a virtual environment

Run:

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**
```bat
.venv\Scripts\activate.bat
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

If PowerShell blocks activation, use Command Prompt or follow Microsoft's guidance for your machine's execution policy. Activation is optional; you can run the environment's Python executable directly.

## 4. Install the project

From the repository root, run:

```bash
python -m pip install -e .
```

The existing repository's editable installation configures SkillForge and PestoLab packages. PestoLab itself uses only the Python standard library.

## 5. Run the demonstration

Run:

```bash
python -m pestolab.cli demo
```

The program loads `examples/pesto_tasks.json`, selects the method-to-experiment task, scores a sample response and prints JSON. Each rubric criterion is either satisfied or missing. The total is the weighted fraction of satisfied criteria.

Expected behavior: the demo response mentions a baseline, an ablation study, a held-out validation set and confidence intervals. The four criteria should all pass and the score should be `1.0`. This is a deterministic demonstration of the sample data, not a result from the PESTO paper.

## 6. Inspect an individual research task

Run:

```bash
python -m pestolab.cli show --task-id literature-to-gap
```

The terminal prints the decision stage, context paragraph, task prompt and each rubric criterion with its required terms. Other sample task IDs are `method-to-experiment` and `results-to-analysis`.

## 7. Score your own response

Run this example:

```bash
python -m pestolab.cli evaluate --task-id method-to-experiment --response "Compare with a baseline; include an ablation study, held-out validation set, and confidence intervals."
```

Replace the quoted response with your own. Keep the full response inside the quotation marks. The tool reports matched and missing terms for each criterion and an overall score between 0 and 1.

## 8. Add or edit tasks

1. Open `examples/pesto_tasks.json` in VS Code, Notepad or another text editor.
2. Find the `"tasks"` array.
3. Copy one task object and paste it before the array's closing bracket.
4. Give the new task a unique `id`, a decision `stage`, a title, context and prompt.
5. Add one or more rubric criteria. Each criterion needs a unique `id`, a description, a non-empty `required_terms` list and an optional positive `weight`.
6. Save the file.
7. Run `show` or `evaluate` with the new task ID.

A criterion passes only when **all** its required phrases appear in the response. Matching is case-insensitive and phrase-aware. This intentionally simple rule is easy to inspect; it does not understand paraphrases or meaning.

## 9. Run automated tests

Install pytest if it is not already available:

```bash
python -m pip install pytest
python -m pytest -q tests/test_pestolab.py
```

To run the repository's complete test suite:

```bash
python -m pytest -q
```

The PestoLab tests check sample loading, full and partial rubric scores, phrase matching, empty responses, duplicate task IDs and invalid weights.

## 10. How the implementation works

- `pestolab/core.py` defines task and criterion data classes, validates JSON, and computes criterion-level phrase coverage.
- `pestolab/cli.py` exposes `demo`, `show` and `evaluate` commands.
- `examples/pesto_tasks.json` contains three small tasks representing a literature gap, experiment design and result interpretation.
- `tests/test_pestolab.py` checks expected behavior and invalid inputs.

The scoring equation is:

```text
score = sum(weights of passed criteria) / sum(weights of all criteria)
```

A criterion is passed only if every phrase listed in its `required_terms` is present. There is no model call or hidden evaluator.

## 11. Evaluation, expected behavior and limitations

The included test suite is the software correctness check. The CLI demo is a smoke test of the sample task and rubric. The score is not an evaluation of scientific quality. It is sensitive to exact wording, can reward irrelevant keyword insertion, and can miss valid synonyms or paraphrases. It does not measure factual accuracy, feasibility, novelty, reproducibility or the usefulness of an idea.

For a more meaningful research project, replace phrase matching with blinded human rubric assessment or a carefully validated judge, test inter-rater agreement, audit rubric coverage and evaluate downstream implementations. Do not compare PestoLab's scores with PESTO's reported benchmark scores.

## 12. Troubleshooting

- **`No module named pestolab`:** run the command from the repository root, where the `pestolab` folder is located.
- **Task file not found:** check that the terminal's current folder is the repository root.
- **Invalid JSON:** reopen `examples/pesto_tasks.json` and check commas, quotation marks and matching braces.
- **Unknown task ID:** use one of the three sample task IDs listed above.
- **A criterion unexpectedly fails:** inspect `missing_terms`; phrase matching does not treat synonyms as equivalent.

## 13. Safe local use

PestoLab reads a local JSON file and prints a score. It does not execute generated code, access the network, upload content, or change system settings. Keep private research notes out of public repositories unless you intend to publish them.
