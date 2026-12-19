# PaperLens: An Explainable, Beginner-Friendly Retrieval-Augmented Research Assistant

**Document type:** Educational research-style paper and implementation report  
**Version:** 1.0  
**Date:** December 2026

## Abstract

Large language models (LLMs) can produce fluent answers but may state unsupported facts, omit source attribution, or rely on knowledge that is incomplete or out of date. Retrieval-Augmented Generation (RAG) addresses part of this problem by retrieving relevant material from an external collection and conditioning answer generation on that evidence. This paper explains the RAG pattern and presents PaperLens, a small local research assistant designed to make the workflow inspectable. PaperLens extracts text from user-provided PDF, TXT, and Markdown documents, splits it into overlapping passages, ranks passages with Term Frequency–Inverse Document Frequency (TF-IDF), and presents the strongest evidence with source and page metadata. It can optionally pass retrieved passages to an OpenAI-compatible language model; without credentials it operates in a deterministic extractive mode. The implementation prioritizes transparency, low setup cost, source inspection, and reproducibility over state-of-the-art retrieval quality. It is an educational baseline, not a full reproduction of any cited research system.

**Keywords:** artificial intelligence, large language models, retrieval-augmented generation, information retrieval, TF-IDF, explainability, research assistant.

## 1. Introduction

A language model generates text from patterns learned during training. Its internal parameters are useful, but they are not a dependable live database of a user's documents. When a user asks a question about a newly uploaded paper, a model may not have seen that paper, may confuse similar concepts, or may give an answer without showing where it came from.

RAG combines two capabilities:

- **Retrieval:** find relevant passages in an external knowledge collection.
- **Generation:** formulate an answer using those passages as supporting context.

The original RAG work by Lewis et al. (2020) formalized a framework that combines a neural retriever with a sequence-to-sequence generator. Later work explores adaptive retrieval, hierarchical indexing, and retrieval evaluation. PaperLens implements a deliberately simpler version so learners can inspect every stage.

## 2. Research problem

How can a beginner build a small document-question-answering system that is locally runnable, inexpensive, and transparent about the evidence behind its answers?

The project addresses four practical requirements:

1. Accept common research-document formats.
2. Retrieve relevant text without requiring a hosted vector database.
3. show the source filename and page where evidence came from.
4. Continue to work when no paid model API is configured.

## 3. Background and related work

### 3.1 Retrieval-Augmented Generation (Lewis et al., 2020)

The original RAG paper combines a retriever that selects documents with a generator that uses the retrieved material. In plain language: search for useful source material first, then write an answer using it. This can make answers more knowledge-grounded than relying on model parameters alone.

PaperLens follows this retrieve-then-answer structure, but replaces the paper's learned dense retrieval and probabilistic formulation with a small TF-IDF search baseline.

### 3.2 Self-RAG (Asai et al., 2023)

Self-RAG studies a model that learns to decide when retrieval is useful and to critique its own generated output using special reflection signals. The central lesson for learners is that retrieval quality and answer quality should be evaluated, not assumed.

PaperLens does not implement Self-RAG's trained reflection tokens or model. Its evidence panel is a simple human-inspection aid, not an equivalent self-critique mechanism.

### 3.3 RAPTOR (Sarthi et al., 2024)

RAPTOR builds a tree of text summaries at multiple levels, allowing retrieval over both detailed passages and higher-level themes. This is useful when a question spans a long document.

PaperLens uses flat overlapping chunks. Hierarchical summaries are a possible future extension; they are not part of the current implementation.

### 3.4 CRAG (Yan et al., 2024)

Corrective RAG investigates how to assess retrieved evidence and take corrective actions when retrieval is weak, including using additional search. The practical lesson is that a RAG system should not blindly trust its top results.

PaperLens exposes the ranked passages and retrieval scores so users can inspect whether the results actually support the question. It does not implement CRAG's evaluator or web-search correction pipeline.

## 4. System design

### 4.1 Pipeline

```text
PDF / TXT / Markdown
        |
        v
Text extraction + source metadata
        |
        v
Overlapping text chunks
        |
        v
TF-IDF vectorization and cosine similarity
        |
        v
Top-k evidence passages + page/source labels
        |
        +--------------------------+
        |                          |
        v                          v
Extractive answer            Optional LLM
(no API key)                 (configured API)
        |                          |
        +------------+-------------+
                     v
          Answer + evidence panel
```

### 4.2 Document ingestion

PDF files are read page by page with pypdf. TXT and Markdown files are decoded as UTF-8 with replacement for malformed characters. Each extracted segment retains its filename and, when available, page number.

Scanned PDFs that contain only images may yield no text. Such files require OCR, which is outside the current version.

### 4.3 Chunking

Long text is divided into passages of configurable size with overlap. Overlap helps avoid losing context when a useful sentence falls near a chunk boundary. Each chunk keeps its original source metadata.

### 4.4 Retrieval

PaperLens uses scikit-learn's TF-IDF vectorizer and cosine similarity. TF-IDF gives higher weight to terms that are distinctive in a document collection and lower weight to terms common across many chunks. It is easy to understand and runs locally.

This is a lexical baseline: it is good when the question and evidence share words, but may miss semantic matches that use different wording. Dense embedding retrieval, hybrid search, and reranking are natural improvements.

### 4.5 Answer construction

In local mode, PaperLens selects concise sentences from the highest-ranked passages and labels each with its source. This is intentionally conservative: it avoids pretending that a separate generative model has reasoned over the evidence.

If an OpenAI-compatible API key is configured, the app can send the question and retrieved passages to the selected model with instructions to answer only from the supplied evidence and cite passage identifiers. Model output must still be checked against the evidence.

## 5. How to use the system

1. Install Python 3.10 or newer.
2. Install dependencies from `requirements.txt`.
3. Start the app using `streamlit run app.py`.
4. Upload research PDFs, TXT, or Markdown notes.
5. Select **Index documents**.
6. Enter a question that can be answered from the uploaded material.
7. Select **Find evidence / answer**.
8. Read the answer and inspect every cited source passage.

The click-by-click guide provides the full operating instructions.

## 6. Evaluation plan

A useful evaluation should measure retrieval and answer quality separately.

### Retrieval evaluation

Create a small test set of questions with manually identified relevant passages. Measure:

- **Recall@k:** fraction of questions for which at least one relevant passage appears in the top k.
- **Precision@k:** fraction of top-k passages judged relevant.
- **Mean Reciprocal Rank (MRR):** rewards placing the first relevant passage near the top.

### Answer evaluation

Have a reviewer score each answer for:

- factual correctness against the source,
- completeness,
- citation correctness,
- unsupported claims,
- clarity.

Compare the local extractive baseline with optional LLM mode on the same questions. Record the model name, prompt, date, document set, and settings so the comparison is reproducible.

No benchmark scores are claimed in this paper because no controlled experiment has been run as part of this repository setup.

## 7. Limitations and risks

- TF-IDF is lexical and may miss paraphrases or conceptual matches.
- PDF text extraction can fail on scanned or unusual layouts.
- Chunk size and overlap affect retrieval results.
- An LLM can hallucinate even when supplied with context.
- Retrieved text may contain malicious instructions. Treat uploaded documents as data, not commands; do not let them override system behavior.
- Local mode summarizes evidence by selecting sentences; it is not a substitute for expert interpretation.
- The current app does not provide user authentication, multi-user isolation, or production-grade document storage.

## 8. Future work

1. Add dense embeddings and a vector index.
2. Add hybrid lexical + semantic retrieval and reranking.
3. Add document-level and hierarchical summaries inspired by RAPTOR.
4. Add retrieval confidence checks and corrective retrieval inspired by CRAG.
5. Build a labeled question/evidence benchmark and report Recall@k, MRR, and citation accuracy.
6. Add OCR for scanned PDFs.
7. Add export of notes and citations.

## 9. Conclusion

RAG is a practical pattern for connecting language models to external documents, but a useful system must make its evidence inspectable. PaperLens provides a small, locally runnable demonstration: it ingests documents, retrieves passages, and shows source metadata before a user relies on an answer. Its deliberately simple TF-IDF baseline makes the retrieval stage understandable and provides a foundation for experimenting with more advanced research ideas.

## References

1. Lewis, P. et al. (2020). **Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.** NeurIPS 2020. https://arxiv.org/abs/2005.11401
2. Asai, A. et al. (2023). **Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection.** https://arxiv.org/abs/2310.11511
3. Sarthi, P. et al. (2024). **RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval.** https://arxiv.org/abs/2401.18059
4. Yan, S.-Q. et al. (2024). **Corrective Retrieval Augmented Generation.** https://arxiv.org/abs/2401.15884

## Reproducibility note

This document is an original educational synthesis. It is not a peer-reviewed publication and does not claim to reproduce the experiments or complete methods of the cited papers. The project code is the runnable artifact associated with this report.
