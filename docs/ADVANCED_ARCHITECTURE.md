# PaperLens Advanced Architecture and Experiments

## New capabilities

### Semantic retrieval

The optional Sentence Transformers integration converts each passage and question into dense vectors. Cosine similarity ranks passages by meaning, helping retrieve paraphrases and related concepts that do not share exact keywords. The default model is `sentence-transformers/all-MiniLM-L6-v2`; it produces 384-dimensional sentence embeddings and is designed for semantic search. The model is downloaded on first use and cached by Streamlit.

### Hybrid retrieval

Hybrid mode combines normalized TF-IDF and semantic similarity:

`hybrid_score = 0.55 × semantic_score + 0.45 × normalized_TFIDF_score`

This is an educational weighted-fusion baseline, not a universally optimal weighting. Tune weights on a labeled dataset before claiming better performance.

### Research paper summarization

The Paper summaries tab extracts each uploaded paper and attempts a structured hosted-model summary when an API key is configured. Without a key or when the service is unavailable, it uses a local extractive summary. The fallback is intentionally described as extractive rather than a faithful abstractive AI summary.

### Educational research implementations

1. **RAG baseline:** retrieve passages, then condition answer generation on the evidence.
2. **Dense semantic retrieval:** use a sentence embedding model and cosine similarity.
3. **Hybrid retrieval:** combine sparse lexical and dense semantic scores.
4. **Retrieval evaluation:** compute Recall@k and reciprocal rank on manually labeled relevance judgments.

These are small educational implementations inspired by the cited research, not complete reproductions of RAG, Self-RAG, RAPTOR, or CRAG.

## Install and run

Base app:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Enable semantic retrieval:

```bash
pip install -r requirements-semantic.txt
streamlit run app.py
```

The first semantic search downloads the embedding model. Subsequent loads use the local model cache. If model download or loading fails, PaperLens reports the issue and falls back to TF-IDF.

## Run automated tests

```bash
pip install -r requirements-dev.txt
pytest -q
python -m compileall -q app.py paperlens tests
```

Tests cover chunking, invalid chunk settings, document ingestion, lexical retrieval, semantic dependency handling, and retrieval metrics. CI runs syntax checks and unit tests.

## Online demo preparation

The repository is structured for a Streamlit Community Cloud deployment:

1. Push the repository to GitHub.
2. Sign in to Streamlit Community Cloud.
3. Select **New app** and choose this repository, branch `main`, and file `app.py`.
4. Add optional secrets only if hosted AI summaries/answers are wanted.
5. Deploy and verify the app using non-confidential sample documents.

No deployment has been performed and no hosting account has been authorized. Public deployment should be explicitly approved by the repository owner. Do not upload private research documents to a public demo.

## Environment variables

- `OPENAI_API_KEY`: optional key for hosted summaries and generated answers.
- `OPENAI_MODEL`: optional chat model name.
- `OPENAI_BASE_URL`: optional OpenAI-compatible API base URL.

Keep secrets in the host's secret manager or local `.env`; never commit them.
