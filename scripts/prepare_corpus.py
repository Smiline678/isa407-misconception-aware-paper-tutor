"""Extract page text and create page-preserving retrieval chunks."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pypdfium2 as pdfium


ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = ROOT / "data" / "papers"
PDF_DIR = PAPER_DIR / "pdf"
PAGE_DIR = ROOT / "data" / "processed" / "pages"
CHUNK_DIR = ROOT / "data" / "processed" / "chunks"

MAX_CHARS = 1800
OVERLAP_CHARS = 200


def clean_text(text: str) -> str:
    """Normalise PDF whitespace without deleting meaningful punctuation."""
    text = text.replace("\x00", " ")
    text = text.replace("\ufffe", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def split_page_text(text: str, max_chars: int = MAX_CHARS, overlap: int = OVERLAP_CHARS):
    """Split one page into overlapping chunks near whitespace boundaries."""
    text = clean_text(text)
    if not text:
        return []

    chunks = []
    start = 0
    while start < len(text):
        target_end = min(len(text), start + max_chars)
        end = target_end

        if target_end < len(text):
            search_start = max(start + max_chars // 2, target_end - 300)
            whitespace = text.rfind(" ", search_start, target_end)
            if whitespace > start:
                end = whitespace

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break
        next_start = max(start + 1, end - overlap)
        if next_start < len(text):
            next_space = text.find(" ", next_start, min(len(text), next_start + 80))
            if next_space != -1:
                next_start = next_space + 1
        start = next_start

    return chunks


def main() -> None:
    PAGE_DIR.mkdir(parents=True, exist_ok=True)
    CHUNK_DIR.mkdir(parents=True, exist_ok=True)

    metadata = json.loads((PAPER_DIR / "metadata.json").read_text(encoding="utf-8"))
    corpus_stats = []

    for paper in metadata:
        paper_id = paper["paper_id"]
        pdf_path = PAPER_DIR / paper["file"]
        page_path = PAGE_DIR / f"{paper_id}.jsonl"
        chunk_path = CHUNK_DIR / f"{paper_id}.jsonl"

        page_records = []
        chunk_records = []

        document = pdfium.PdfDocument(pdf_path)
        try:
            for page_index in range(len(document)):
                page_number = page_index + 1
                page = document[page_index]
                text_page = page.get_textpage()
                text = clean_text(text_page.get_text_range())
                page_records.append(
                    {
                        "paper_id": paper_id,
                        "page": page_number,
                        "text": text,
                    }
                )

                for chunk_index, chunk_text in enumerate(split_page_text(text), start=1):
                    chunk_records.append(
                        {
                            "chunk_id": f"{paper_id}_p{page_number:03d}_c{chunk_index:02d}",
                            "paper_id": paper_id,
                            "page_start": page_number,
                            "page_end": page_number,
                            "text": chunk_text,
                        }
                    )
        finally:
            document.close()

        with page_path.open("w", encoding="utf-8") as stream:
            for record in page_records:
                stream.write(json.dumps(record, ensure_ascii=False) + "\n")

        with chunk_path.open("w", encoding="utf-8") as stream:
            for record in chunk_records:
                stream.write(json.dumps(record, ensure_ascii=False) + "\n")

        corpus_stats.append(
            {
                "paper_id": paper_id,
                "title": paper["title"],
                "pages": len(page_records),
                "chunks": len(chunk_records),
                "characters": sum(len(record["text"]) for record in page_records),
            }
        )

        print(
            f"{paper_id}: {len(page_records)} pages, "
            f"{len(chunk_records)} chunks"
        )

    stats_path = ROOT / "data" / "processed" / "corpus_stats.json"
    stats_path.write_text(
        json.dumps(corpus_stats, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote corpus statistics to {stats_path}")


if __name__ == "__main__":
    main()
