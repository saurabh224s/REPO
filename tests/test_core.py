import pytest

from paperlens.core import Passage, build_passages, recall_at_k, reciprocal_rank, retrieve, split_into_chunks, summarize_extractive


class DummyEmbedder:
    """Deterministic stand-in to test ranking logic without downloading a model."""
    def encode(self, texts, normalize_embeddings=True, convert_to_numpy=True):
        import numpy as np
        vectors = []
        for text in texts:
            lower = text.lower()
            vectors.append([1.0 if "neural" in lower else 0.0, 1.0 if "cat" in lower else 0.0])
        return np.asarray(vectors, dtype=float)


def test_chunking_covers_text_and_overlaps():
    text = " ".join(f"word{i}" for i in range(120))
    chunks = split_into_chunks(text, size=100, overlap=20)
    assert len(chunks) > 1
    assert all(chunk for chunk in chunks)


def test_chunking_rejects_invalid_overlap():
    with pytest.raises(ValueError):
        split_into_chunks("hello", size=10, overlap=10)


def test_build_passages_from_markdown_bytes():
    passages = build_passages([("notes.md", b"Retrieval augmented generation uses external evidence.")])
    assert passages
    assert passages[0].source == "notes.md"
    assert passages[0].page is None


def test_tfidf_retrieval_ranks_matching_evidence():
    passages = [
        Passage("Cats are mammals and have fur.", "a.txt", None, 1),
        Passage("Neural retrieval finds documents relevant to a query.", "b.txt", None, 2),
    ]
    results = retrieve("How does neural retrieval find documents?", passages, mode="tfidf")
    assert results
    assert results[0][0].source == "b.txt"


def test_semantic_mode_requires_embedder():
    with pytest.raises(RuntimeError):
        retrieve("meaning search", [Passage("semantic matching", "x", None, 1)], mode="semantic")


def test_hybrid_retrieval_uses_semantic_embedder():
    passages = [
        Passage("Cats are mammals.", "cats.txt", None, 1),
        Passage("Neural retrieval finds documents.", "neural.txt", None, 2),
    ]
    results = retrieve("neural search", passages, mode="hybrid", embedder=DummyEmbedder())
    assert results[0][0].source == "neural.txt"


def test_retrieval_metrics():
    assert recall_at_k({2, 4}, [1, 2, 3], 3) == 0.5
    assert reciprocal_rank({3}, [1, 2, 3]) == pytest.approx(1 / 3)


def test_extractive_summary_returns_source_text():
    text = ("Retrieval augmented generation connects language models to external knowledge. "
            "A retriever selects passages from a document collection. "
            "A generator uses retrieved evidence to produce an answer. "
            "The approach can improve grounding but retrieval errors remain possible.")
    summary = summarize_extractive(text, max_sentences=2)
    assert summary
    assert all(fragment in text for fragment in summary.split(". ") if fragment)
