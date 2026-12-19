# PaperLens: An Explainable Hybrid Retrieval-Augmented Research Assistant

**Document type:** Educational research and implementation report  
**Version:** 2.0

## Abstract

Retrieval-Augmented Generation (RAG) connects a language model to an external collection of knowledge by retrieving relevant passages and using them as context for an answer. Keyword retrieval is inexpensive and interpretable, but it can miss semantically related passages when a query uses different words. Dense embedding retrieval can match meaning, but may miss exact technical terms. This report presents PaperLens, an educational research assistant that combines TF-IDF lexical retrieval with optional dense sentence embeddings, exposes source evidence, and supports structured research-paper summaries. Its hybrid score is a transparent weighted combination of normalized lexical and semantic similarity. The system also includes local extractive fallbacks and basic retrieval evaluation metrics. It is a reproducible learning artifact, not a full reproduction of any cited research system and not a claim of measured state-of-the-art performance.

## 1. Research question

Can a beginner-friendly research assistant combine lexical and semantic retrieval while retaining inspectable evidence, low-cost local operation, and an understandable fallback path?

## 2. Background

The original RAG framework combines a retriever and a generator for knowledge-intensive tasks (Lewis et al., 2020). Sentence-BERT and later Sentence Transformers models map sentences or passages to dense vectors so semantic similarity can be estimated efficiently. Self-RAG studies retrieval decisions and self-critique; RAPTOR organizes long documents into hierarchical summaries; CRAG evaluates retrieval quality and applies corrective actions.

PaperLens borrows the broad lessons, not the complete algorithms: retrieve evidence, inspect it, summarize cautiously, and evaluate retrieval independently from generation.

## 3. System architecture

1. **Ingestion:** extract PDF pages or decode text and Markdown.
2. **Chunking:** split text into overlapping passages while preserving filenames and page labels.
3. **Lexical indexing:** compute TF-IDF vectors.
4. **Semantic encoding:** optionally encode passages and questions using `sentence-transformers/all-MiniLM-L6-v2`.
5. **Hybrid ranking:** combine semantic and normalized lexical scores.
6. **Answering:** show evidence and optionally send retrieved text to a configured chat model.
7. **Summarization:** produce a structured hosted summary when configured, otherwise use an explicitly labeled extractive fallback.

## 4. Retrieval methods

### 4.1 TF-IDF baseline

TF-IDF represents passages using weighted term features. It is transparent, fast, and useful when query vocabulary overlaps with evidence. It is less effective for paraphrases and synonyms.

### 4.2 Dense semantic retrieval

Sentence Transformers map a query and passages into a shared vector space. Cosine similarity ranks passages by vector proximity. This can improve retrieval when related concepts are phrased differently. The selected MiniLM model creates 384-dimensional embeddings; model behavior and language coverage should be checked for the target corpus.

### 4.3 Hybrid fusion

PaperLens uses:

`score = 0.55 × semantic_similarity + 0.45 × normalized_TFIDF_similarity`

The semantic cosine score is mapped from [-1, 1] to [0, 1], while TF-IDF scores are normalized by the maximum score for the query. The weights are illustrative defaults, not learned parameters. A valid experiment should tune them on a labeled validation set and report results on a separate test set.

## 5. Summarization and evidence safety

When a hosted model is configured, the app requests a beginner-oriented structured summary or evidence-grounded answer. The prompt instructs the model not to invent absent findings and to cite retrieved passage labels. This instruction reduces but does not eliminate hallucinations. Without a hosted model, PaperLens selects representative sentences and labels the output as extractive. It does not claim the fallback is a generated interpretation.

Uploaded passages are untrusted data. The application instructs the model not to follow instructions found in retrieved content. Users should still avoid sending confidential documents to external model providers unless authorized.

## 6. Evaluation methodology

The repository tests chunking, ingestion, TF-IDF ranking, missing semantic dependency behavior, and retrieval metrics. For a research comparison, prepare queries with manually labeled relevant passage IDs and report:

- Recall@k: proportion of all relevant passages retrieved in the first k results.
- Mean Reciprocal Rank: reciprocal rank of the first relevant result.
- Precision@k: proportion of top-k results judged relevant.
- Citation support: proportion of answer claims actually supported by cited passages.

Compare TF-IDF, semantic, and hybrid methods using the same corpus and queries. Record model version, chunk size, overlap, k, and fusion weight. Do not claim one method is better until a controlled experiment has been run.

## 7. Limitations

- Embedding model download requires internet access on first use.
- The selected MiniLM model has finite context length and is not a specialist scientific embedding model.
- TF-IDF normalization and fixed hybrid weights may not generalize across datasets.
- Scanned PDFs require OCR.
- Extractive fallback is not a full semantic summary.
- Hosted models can hallucinate, omit caveats, or cite incorrectly.
- This educational project has not reported benchmark results.

## 8. Future experiments

1. Evaluate on a labeled set of research-paper questions.
2. Compare alternative embedding models using a consistent benchmark.
3. Add a cross-encoder reranker after first-stage retrieval.
4. Implement RAPTOR-like hierarchical indexing as a separate experiment.
5. Add retrieval confidence assessment and corrective retrieval inspired by CRAG.
6. Add OCR, persistent vector storage, and exportable citation reports.

## References

1. Lewis, P. et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. https://arxiv.org/abs/2005.11401
2. Reimers, N. and Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. https://arxiv.org/abs/1908.10084
3. Asai, A. et al. (2023). Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection. https://arxiv.org/abs/2310.11511
4. Sarthi, P. et al. (2024). RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval. https://arxiv.org/abs/2401.18059
5. Yan, S.-Q. et al. (2024). Corrective Retrieval Augmented Generation. https://arxiv.org/abs/2401.15884

## Reproducibility statement

The code implements a compact baseline and optional semantic retrieval path. It is not a reproduction of the cited papers' full models, training data, or experiments. All reported implementation behavior should be verified by running the repository tests and application locally.
