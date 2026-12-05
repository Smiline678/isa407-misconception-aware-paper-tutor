# Paper download policy

Third-party paper PDFs are not stored in the Git repository.

The repository keeps:

- paper title and author metadata;
- arXiv source and PDF URLs;
- the exact PDF filenames expected by the processing scripts.

Reproduce the local corpus with:

```bash
python scripts/download_papers.py
python scripts/prepare_corpus.py
```

This keeps the Git repository smaller and avoids redistributing PDFs whose
redistribution terms are governed by their original sources.

