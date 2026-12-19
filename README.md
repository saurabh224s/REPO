# AI Research & Implementation Lab

PaperLens is an educational research assistant for reading AI papers, searching their content, summarizing documents, and inspecting answer evidence.

## Start quickly

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit. Upload PDF/TXT/Markdown documents and click **Index / replace documents**.

## Features

- PDF, TXT, and Markdown ingestion with source/page metadata.
- TF-IDF keyword retrieval included in the base installation.
- Dense semantic retrieval using Sentence Transformers (included in the standard installation).
- Hybrid retrieval combining lexical and semantic scores.
- Structured hosted AI summaries and evidence-grounded answers when configured (OpenAI-compatible API).
- Local extractive summary and answer fallback without an API key.
- Retrieval experiments and automated unit tests.

## New research implementation: CASCADE / SkillForge

This repository now includes an educational research brief on the December 2026 *Nature Machine Intelligence* paper [Cumulative agentic skill creation through autonomous development and evolution](https://doi.org/10.1038/s42256-026-01350-5).

**SkillForge** is a small, safe, local command-line project illustrating persistent skill retrieval and reuse. It stores skill metadata and outcomes in JSON, retrieves skills for later requests, and runs only allowlisted deterministic actions. It is not a reproduction of CASCADE and does not claim the paper's benchmark results.

Quick start from the repository root:

```bash
python -m venv .venv
# Activate the environment using the instructions in docs/SKILLFORGE_GUIDE.md
python -m pip install -e .
python -m skillforge.cli demo
python -m skillforge.cli list
```

- [CASCADE research brief and easy explanation](docs/CASCADE_RESEARCH_BRIEF.md)
- [SkillForge zero-to-running click-by-click guide](docs/SKILLFORGE_GUIDE.md)
- [Sample tasks](examples/sample_tasks.json)

## Enable semantic search

```bash
pip install -r requirements.txt
```

The first semantic search downloads `sentence-transformers/all-MiniLM-L6-v2`. See [advanced setup](docs/ADVANCED_GUIDE.md).

## Run tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q
python -m compileall -q app.py paperlens skillforge tests
```

## Documentation

- [Research paper](docs/RESEARCH_PAPER.md)
- [AI papers catalog](docs/PAPERS_CATALOG.md)
- [Original click-by-click guide](docs/CLICK_BY_CLICK_GUIDE.md)
- [Advanced click-by-click guide](docs/ADVANCED_GUIDE.md)
- [Architecture and experiments](docs/ADVANCED_ARCHITECTURE.md)

## Online demo

The project is prepared for Streamlit Community Cloud, but is not deployed. Hosting authorization and account setup are required before publishing. See the advanced guide.

## Important limitations

The semantic model is optional and requires a first-time download. Similarity scores are ranking signals, not proof. Hosted summaries/answers can be wrong and must be checked against original passages. SkillForge uses basic keyword overlap and deterministic toy actions; it is not an autonomous agent or a benchmark-validated reproduction of CASCADE. The projects are educational implementations, not benchmark-validated reproductions of the cited papers.


## New research implementation: PESTO / PestoLab

This repository now includes an educational brief on **PESTO (Paper-Extracted Surrogate Task Optimization)**, a December 2026 arXiv paper about training language models to guide research using focused paper-derived decision tasks and criterion-level rubrics.

**PestoLab** is a small offline Python project that demonstrates the task/rubric representation and deterministic criterion scoring. It is not a reproduction of the paper's 27B-model SFT/RL training or reported results.

Quick start from the repository root:

```bash
python -m pestolab.cli demo
python -m pestolab.cli show --task-id literature-to-gap
python -m pestolab.cli evaluate --task-id method-to-experiment --response "Compare with a baseline; include an ablation study, held-out validation set, and confidence intervals."
```

- [PESTO research brief and beginner explanation](docs/PESTO_RESEARCH_BRIEF.md)
- [PestoLab complete click-by-click setup and usage guide](docs/PESTOLAB_GUIDE.md)
- [Sample research-decision tasks and rubrics](examples/pesto_tasks.json)
