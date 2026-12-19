# AI Research & Implementation Lab

A beginner-friendly lab for understanding modern AI research papers and reproducing their core ideas in small, runnable projects.

## Featured project: PaperLens — a local Retrieval-Augmented Generation (RAG) research assistant

PaperLens lets you upload PDF, TXT, or Markdown documents, search for relevant passages, and produce evidence-grounded answers with source/page references. It runs locally and does not require an API key. An optional OpenAI-compatible model can be enabled for generated answers.

### Quick start

1. Install Python 3.10 or newer.
2. Clone or download this repository and open the folder in a terminal.
3. Create and activate a virtual environment.
4. Install dependencies with `pip install -r requirements.txt`.
5. Run `streamlit run app.py`.
6. Open the local URL printed by Streamlit (usually http://localhost:8501).
7. Upload a PDF/TXT/MD file, click **Index documents**, enter a question, and click **Find evidence / answer**.

See [the click-by-click guide](docs/CLICK_BY_CLICK_GUIDE.md) for beginner-friendly steps and troubleshooting.

## What's inside

| Path | Purpose |
|---|---|
| `docs/RESEARCH_PAPER.md` | Original educational research-style paper explaining RAG and the project |
| `docs/PAPERS_CATALOG.md` | Selected AI research papers with plain-language summaries |
| `docs/CLICK_BY_CLICK_GUIDE.md` | Setup, run, and usage instructions |
| `app.py` | Working Streamlit RAG application |
| `requirements.txt` | Python dependencies |
| `.env.example` | Optional model configuration |

## Research foundation

The project is informed by the original RAG paper (Lewis et al., 2020), Self-RAG (Asai et al., 2023), RAPTOR (Sarthi et al., 2024), and CRAG (Yan et al., 2024). Read the [paper catalog](docs/PAPERS_CATALOG.md) and [research paper](docs/RESEARCH_PAPER.md).

## How it works

1. **Load** uploaded documents and extract their text.
2. **Chunk** text into overlapping passages.
3. **Index** passages with TF-IDF (a transparent lexical retrieval baseline).
4. **Retrieve** the most relevant passages for a question.
5. **Answer** using cited evidence. Without a model key, PaperLens returns source excerpts. With an optional OpenAI-compatible endpoint, it asks the model to answer only from retrieved passages.
6. **Inspect** the source passages and page numbers to verify the answer.

> Important: retrieval can miss relevant passages and a language model can still make mistakes. Always open and verify the cited source before relying on an answer.

## Optional LLM mode

Copy `.env.example` to `.env` and set `OPENAI_API_KEY` plus `OPENAI_MODEL`. The app uses the OpenAI-compatible Chat Completions API only when a key is configured. Do not commit secrets. If no key is set, the local extractive mode works.

## Requirements

- Python 3.10+
- Internet access to install Python packages
- Optional API key for generated answers; not required for core functionality

## License and attribution

Research papers remain the property of their authors/publishers. This repository provides original summaries and an educational implementation; consult each paper's license before redistributing its full text. Code in this repository is provided under the MIT License (see `LICENSE`).

## Project status

This is a learning/reproduction project, not a benchmark-validated reproduction of the papers' full experimental systems. It implements a small, explainable RAG baseline suitable for learning and experimentation.
