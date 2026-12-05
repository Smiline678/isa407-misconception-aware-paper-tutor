"""Page-aware TF-IDF retrieval over the processed paper corpus."""

from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    paper_id: str
    page_start: int
    page_end: int
    text: str


def load_chunks(chunk_dir: Path) -> list[Chunk]:
    chunks = []
    for path in sorted(chunk_dir.glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                chunks.append(Chunk(**json.loads(line)))
    if not chunks:
        raise ValueError(f"No chunks found in {chunk_dir}")
    return chunks


class TfidfRetriever:
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True,
            norm="l2",
        )
        self.matrix = self.vectorizer.fit_transform(chunk.text for chunk in chunks)
        self.indices_by_paper: dict[str, list[int]] = defaultdict(list)
        for index, chunk in enumerate(chunks):
            self.indices_by_paper[chunk.paper_id].append(index)

    def retrieve(self, paper_id: str, query: str, top_k: int = 5) -> list[dict]:
        if paper_id not in self.indices_by_paper:
            raise KeyError(f"Unknown paper_id: {paper_id}")

        query_vector = self.vectorizer.transform([query])
        candidate_indices = self.indices_by_paper[paper_id]
        candidate_scores = self.matrix[candidate_indices] @ query_vector.T
        scores = candidate_scores.toarray().ravel()

        ranked_positions = scores.argsort()[::-1][:top_k]
        results = []
        for position in ranked_positions:
            chunk_index = candidate_indices[int(position)]
            record = asdict(self.chunks[chunk_index])
            record["score"] = float(scores[int(position)])
            results.append(record)
        return results
