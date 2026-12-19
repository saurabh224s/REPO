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

## Enable semantic search

```bash
pip install -r requirements.txt
```

The first semantic search downloads `sentence-transformers/all-MiniLM-L6-v2`. See [advanced setup](docs/ADVANCED_GUIDE.md).

## Run tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q
python -m compileall -q app.py paperlens tests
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

The semantic model is optional and requires a first-time download. Similarity scores are ranking signals, not proof. Hosted summaries/answers can be wrong and must be checked against original passages. The project is an educational implementation, not a benchmark-validated reproduction of the cited papers.
