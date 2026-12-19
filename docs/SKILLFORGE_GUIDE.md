# SkillForge: Complete Beginner Setup and Click-by-Click Guide

SkillForge is a small, local project inspired by the skill-memory idea in the CASCADE paper. It shows how a program can retrieve a reusable procedure, execute a safe action, and remember usage across sessions.

**Important:** SkillForge is an educational prototype. It does not reproduce CASCADE, call an LLM, execute generated code, or achieve the paper's benchmark results.

## 1. What you will build

You will run a command-line assistant with three built-in skills:

- Count words and characters.
- Extract frequent keywords.
- Create a simple extractive summary.

The assistant stores skills and their usage statistics in `.skillforge/skills.json`. The next time you run it, the stored state is loaded again.

## 2. Install the prerequisites

You need:
- A computer running Windows 10/11, macOS or Linux.
- Python 3.10 or newer (Python 3.11 is recommended).
- Git (optional if you download the repository ZIP).
- A terminal: PowerShell on Windows, Terminal on macOS, or a shell on Linux.

### Check Python

1. Open the Start menu (Windows) or Applications (macOS).
2. Open PowerShell or Terminal.
3. Type `python --version` and press Enter.
4. If that command is not found, try `python3 --version`.
5. Install Python from https://www.python.org/downloads/ if needed. On Windows, enable the option to add Python to PATH during installation.
6. Close and reopen the terminal, then check the version again.

## 3. Get the project files

### Option A — Download ZIP

1. Open https://github.com/saurabh224s/REPO
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Open your Downloads folder.
5. Extract the ZIP file.
6. Open a terminal in the extracted `REPO-main` folder.

### Option B — Clone with Git

1. Open PowerShell or Terminal.
2. Move to the folder where you keep projects, for example `cd Documents`.
3. Run:

```bash
git clone https://github.com/saurabh224s/REPO.git
cd REPO
```

## 4. Open the project folder

Make sure the current terminal directory is the repository root—the folder containing `README.md`, `app.py`, `skillforge` and `tests`.

To list files:
- Windows PowerShell: `dir`
- macOS/Linux: `ls`

## 5. Create a virtual environment

Run:

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt instead:
```bat
.venv\\Scripts\\activate.bat
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

A successful activation usually displays `(.venv)` at the start of your terminal prompt.

## 6. Install SkillForge

From the repository root, run:

```bash
python -m pip install --upgrade pip
python -m pip install -e .
```

SkillForge uses only the Python standard library, so no model download or API key is needed.

## 7. Run the demo

Run:

```bash
python -m skillforge.cli demo
```

The program performs three sample tasks and prints JSON results. It creates a local memory file at `.skillforge/skills.json`.

## 8. Inspect the saved skills

Run:

```bash
python -m skillforge.cli list
```

You should see the built-in skills and their usage counts. Run the demo again and list the skills once more. The counts should increase because the JSON memory persists across runs.

## 9. Try your own tasks

The format is `intent :: text`. Examples:

```bash
python -m skillforge.cli run "count words :: Persistent memory helps an agent reuse a successful procedure."
python -m skillforge.cli run "extract keywords :: Agents can retrieve and reuse validated skills."
python -m skillforge.cli run "summarize :: A skill is a reusable procedure. Memory makes it available in a later session."
```

The first part is used to retrieve a skill. The text after `::` is passed to the selected action.

## 10. Teach an additional skill

You can add a new skill definition, but its action must be one of the safe built-in functions. For example:

```bash
python -m skillforge.cli teach --id "my-keywords" --name "Find key terms" --description "Find important terms in text" --triggers "key terms,important terms,keywords" --action extract_keywords
```

Then inspect it:

```bash
python -m skillforge.cli list
```

Try it:

```bash
python -m skillforge.cli run "find key terms :: Persistent skill memory can help agents reuse useful procedures."
```

SkillForge rejects unknown actions. It does not run shell commands or arbitrary code from the memory file.

## 11. Run the small routing evaluation

Run:

```bash
python -m skillforge.cli evaluate
```

This checks whether three simple requests route to the expected built-in skills. It is only a toy software check—not SciSkillBench and not comparable to the CASCADE paper's reported results.

## 12. Run automated tests

Install development dependencies from the repository root:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m compileall -q app.py paperlens skillforge tests
```

All tests should pass before you consider modifying the project further. If a test fails, read the assertion and traceback; do not ignore it.

## 13. Understand the project files

| File | Purpose |
|---|---|
| `skillforge/core.py` | Skill data model, retrieval, safe actions and persistent JSON memory |
| `skillforge/cli.py` | Commands for demo, run, teach, list and evaluate |
| `tests/test_skillforge.py` | Tests for persistence, routing and safety |
| `examples/sample_tasks.json` | Example requests and expected actions |
| `docs/CASCADE_RESEARCH_BRIEF.md` | Paper summary and technical explanation |

## 14. How the implementation works

1. **Store:** `SkillStore` loads skill records from JSON or creates three defaults.
2. **Retrieve:** `SkillEngine` compares request words with each skill's name, description and trigger phrases.
3. **Select:** the highest-overlap skill is selected; no match returns a clear message.
4. **Execute:** the selected action is looked up in a fixed allowlist. No dynamic Python evaluation or shell execution is used.
5. **Record:** successful use increments the skill's counters and writes the JSON file.
6. **Reuse:** a later process loads the same file and can retrieve the skill again.

This mirrors the *concept* of cumulative skill reuse while leaving out CASCADE's LLM reasoning, multi-agent collaboration and scientific tool ecosystem.

## 15. Troubleshooting

- **`python` not found:** install Python and reopen the terminal; try `python3`.
- **`No module named skillforge`:** run the command from the repository root and repeat `python -m pip install -e .`.
- **PowerShell activation blocked:** use Command Prompt activation or run `.venv\\Scripts\\python.exe -m skillforge.cli demo` directly.
- **A task has no matching skill:** include clear words such as `count words`, `keywords` or `summarize` before `::`.
- **Want to reset the demo:** stop the program and delete `.skillforge/skills.json`; the next run recreates the default skills.
- **JSON file looks corrupted:** move it aside and run the command again to create a fresh default store.

## 16. Safety and limitations

- Do not store secrets, credentials or private data in the skill memory file.
- The action allowlist is intentionally small.
- Keyword overlap is a basic retrieval baseline, not semantic understanding.
- Extractive summaries are not equivalent to a language model's factual synthesis.
- A successful function call does not prove a scientific conclusion is correct.
- Review any skill before trusting it in a real workflow.

## 17. Next steps

After understanding this baseline, useful extensions include embedding-based skill retrieval, versioned skills, explicit human approval, task-specific evaluation sets, and sandboxed tool execution. These should be added with tests and audit logs before any autonomous execution is enabled.
