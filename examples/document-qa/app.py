"""Deterministic, local document retrieval and extractive Q&A demo.

No API key, model download, or third-party dependency is required. This is a
teaching implementation of ingestion, chunking, lexical retrieval, citations,
and abstention—not a generative LLM or production RAG service.
"""
from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

TOKEN_RE = re.compile(r"[a-z0-9]+", re.I)
STOPWORDS = {"a", "an", "and", "are", "as", "at", "be", "by", "does", "for", "from", "how", "in", "is", "it", "of", "on", "or", "that", "the", "this", "to", "was", "what", "when", "where", "which", "who", "why", "with"}
SENTENCE_RE = re.compile(r"(?<=[.!?])\s+")


@dataclass(frozen=True)
class Chunk:
    source: str
    chunk_id: str
    text: str


@dataclass(frozen=True)
class SearchResult:
    source: str
    chunk_id: str
    text: str
    score: float


def tokenize(text: str) -> list[str]:
    return [token.lower() for token in TOKEN_RE.findall(text) if token.lower() not in STOPWORDS]


def chunk_text(source: str, text: str, max_words: int = 100, overlap: int = 20) -> list[Chunk]:
    if max_words < 1 or overlap < 0 or overlap >= max_words:
        raise ValueError("require max_words >= 1 and 0 <= overlap < max_words")
    words = text.split()
    chunks: list[Chunk] = []
    step = max_words - overlap
    for start in range(0, len(words), step):
        body = " ".join(words[start : start + max_words]).strip()
        if body:
            chunks.append(Chunk(source, f"{Path(source).stem}-{len(chunks) + 1:03d}", body))
        if start + max_words >= len(words):
            break
    return chunks


class Retriever:
    """Small BM25-style retriever with an in-memory index."""

    def __init__(self, chunks: Iterable[Chunk]):
        self.chunks = list(chunks)
        if not self.chunks:
            raise ValueError("at least one non-empty chunk is required")
        self.docs = [Counter(tokenize(chunk.text)) for chunk in self.chunks]
        self.lengths = [sum(doc.values()) for doc in self.docs]
        self.avgdl = sum(self.lengths) / len(self.lengths) or 1.0
        df = Counter()
        for doc in self.docs:
            df.update(doc.keys())
        self.idf = {
            term: math.log(1 + (len(self.docs) - freq + 0.5) / (freq + 0.5))
            for term, freq in df.items()
        }

    def search(self, query: str, limit: int = 3) -> list[SearchResult]:
        terms = tokenize(query)
        if not terms or limit < 1:
            return []
        k1, b = 1.5, 0.75
        results: list[SearchResult] = []
        for chunk, doc, length in zip(self.chunks, self.docs, self.lengths):
            score = 0.0
            for term in terms:
                tf = doc.get(term, 0)
                if tf:
                    denom = tf + k1 * (1 - b + b * length / self.avgdl)
                    score += self.idf.get(term, 0.0) * (tf * (k1 + 1)) / denom
            if score > 0:
                results.append(SearchResult(chunk.source, chunk.chunk_id, chunk.text, score))
        return sorted(results, key=lambda item: (-item.score, item.source, item.chunk_id))[:limit]


def load_corpus(folder: Path, max_words: int = 100, overlap: int = 20) -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in sorted(folder.glob("*.md")):
        chunks.extend(chunk_text(path.name, path.read_text(encoding="utf-8"), max_words, overlap))
    if not chunks:
        raise ValueError(f"no Markdown documents found in {folder}")
    return chunks


def answer_question(retriever: Retriever, question: str, threshold: float = 0.15) -> dict:
    results = retriever.search(question, limit=3)
    if not results or results[0].score < threshold:
        return {"answer": "I don't have enough evidence in the indexed documents to answer that.", "abstained": True, "sources": []}
    best = results[0]
    sentences = [part.strip() for part in SENTENCE_RE.split(best.text) if part.strip()]
    query_terms = set(tokenize(question))
    ranked = sorted(
        enumerate(sentences),
        key=lambda pair: (-len(query_terms.intersection(tokenize(pair[1]))), pair[0]),
    )
    sentence = ranked[0][1] if ranked else best.text
    return {
        "answer": sentence,
        "abstained": False,
        "sources": [{"source": best.source, "chunk_id": best.chunk_id, "score": round(best.score, 4), "quote": best.text}],
    }


def run_evaluation(retriever: Retriever, dataset_path: Path, threshold: float = 0.15) -> dict:
    cases = json.loads(dataset_path.read_text(encoding="utf-8"))
    passed = 0
    details = []
    for case in cases:
        result = answer_question(retriever, case["question"], threshold)
        expected = case["expected_source"]
        ok = (result["abstained"] if expected is None else
              not result["abstained"] and any(s["source"] == expected for s in result["sources"]))
        passed += int(ok)
        details.append({"id": case["id"], "passed": ok, "expected_source": expected, "actual_sources": [s["source"] for s in result["sources"]], "abstained": result["abstained"]})
    return {"passed": passed, "total": len(cases), "accuracy": passed / len(cases) if cases else 0.0, "cases": details}


def main() -> int:
    parser = argparse.ArgumentParser(description="Local, deterministic document Q&A teaching demo")
    parser.add_argument("--corpus", type=Path, default=Path("corpus"))
    parser.add_argument("--eval", type=Path, default=Path("evaluation/questions.json"))
    parser.add_argument("--threshold", type=float, default=0.15)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    search = sub.add_parser("search")
    search.add_argument("question")
    ask = sub.add_parser("ask")
    ask.add_argument("question")
    sub.add_parser("evaluate")
    args = parser.parse_args()
    retriever = Retriever(load_corpus(args.corpus))
    if args.command == "list":
        for source in sorted({chunk.source for chunk in retriever.chunks}):
            print(source)
    elif args.command == "search":
        for result in retriever.search(args.question):
            print(json.dumps(asdict(result), ensure_ascii=False))
    elif args.command == "ask":
        print(json.dumps(answer_question(retriever, args.question, args.threshold), indent=2, ensure_ascii=False))
    else:
        report = run_evaluation(retriever, args.eval, args.threshold)
        print(json.dumps(report, indent=2))
        return 0 if report["passed"] == report["total"] else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
