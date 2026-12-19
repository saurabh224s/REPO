"""Core retrieval and evaluation functions for PaperLens."""
from __future__ import annotations

import io
import re
from collections import Counter
from dataclasses import dataclass
from typing import Optional

from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class Passage:
    text: str
    source: str
    page: Optional[int] = None
    index: int = 0


def extract_document(name: str, raw: bytes) -> list[tuple[str, Optional[int]]]:
    lower = name.lower()
    if lower.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(raw))
        return [(page.extract_text() or "", i + 1) for i, page in enumerate(reader.pages)]
    if lower.endswith((".txt", ".md", ".markdown")):
        return [(raw.decode("utf-8", errors="replace"), None)]
    return []


def split_into_chunks(text: str, size: int = 1100, overlap: int = 180) -> list[str]:
    if size < 1 or overlap < 0 or overlap >= size:
        raise ValueError("Require size > overlap >= 0.")
    text = re.sub(r"\s+", " ", text).strip()
    chunks, start = [], 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            boundary = text.rfind(" ", start + size // 2, end)
            if boundary > start:
                end = boundary
        piece = text[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks


def build_passages(documents: list[tuple[str, bytes]]) -> list[Passage]:
    output = []
    for name, raw in documents:
        for page_text, page in extract_document(name, raw):
            for chunk in split_into_chunks(page_text):
                output.append(Passage(chunk, name, page, len(output) + 1))
    return output


def _tfidf_scores(question: str, texts: list[str]):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=50000)
    try:
        matrix = vectorizer.fit_transform(texts + [question])
        return cosine_similarity(matrix[-1], matrix[:-1]).ravel()
    except ValueError:
        return __import__("numpy").zeros(len(texts))


def retrieve(question: str, passages: list[Passage], top_k: int = 5,
             mode: str = "hybrid", embedder=None):
    if not question.strip() or not passages:
        return []
    texts = [p.text for p in passages]
    lexical = _tfidf_scores(question, texts)
    if mode == "tfidf":
        scores = lexical
    elif mode in ("semantic", "hybrid"):
        if embedder is None:
            raise RuntimeError("Semantic retrieval needs the optional sentence-transformers package and a loaded embedding model.")
        vectors = embedder.encode(texts + [question], normalize_embeddings=True, convert_to_numpy=True)
        semantic = vectors[:-1] @ vectors[-1]
        semantic = (semantic + 1.0) / 2.0
        if mode == "semantic":
            scores = semantic
        else:
            lexical_max = lexical.max() if lexical.size else 0.0
            lexical = lexical / lexical_max if lexical_max > 0 else lexical
            scores = 0.55 * semantic + 0.45 * lexical
    else:
        raise ValueError("mode must be tfidf, semantic, or hybrid")
    ranked = scores.argsort()[::-1][:max(1, top_k)]
    return [(passages[int(i)], float(scores[int(i)])) for i in ranked if scores[int(i)] > 0]


def _words(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]{2,}", text.lower()))


def summarize_extractive(text: str, max_sentences: int = 6) -> str:
    """Simple transparent fallback: rank sentences by central vocabulary and lead position."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if len(s.strip()) > 35]
    if not sentences:
        return "Not enough extractable text to summarize. Scanned PDFs may need OCR."
    frequencies = Counter(re.findall(r"[a-z0-9]{2,}", text.lower()))
    ranked = []
    for i, sentence in enumerate(sentences):
        tokens = _words(sentence)
        centrality = sum(frequencies.get(token, 0) for token in tokens) / max(len(tokens), 1)
        lead_bonus = 1.0 / (1 + i * 0.12)
        ranked.append((centrality * lead_bonus, i, sentence))
    chosen = sorted(ranked, reverse=True)[:max_sentences]
    return " ".join(item[2] for item in sorted(chosen, key=lambda item: item[1]))


def recall_at_k(relevant: set[int], ranked_ids: list[int], k: int) -> float:
    if not relevant:
        return 0.0
    return len(relevant.intersection(ranked_ids[:k])) / len(relevant)


def reciprocal_rank(relevant: set[int], ranked_ids: list[int]) -> float:
    for rank, item in enumerate(ranked_ids, start=1):
        if item in relevant:
            return 1.0 / rank
    return 0.0
