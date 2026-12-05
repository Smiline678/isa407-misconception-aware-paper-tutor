# GitHub Repository Workflow

## Repository status

The project is prepared as a standalone Git repository.

Recommended repository:

- owner: the GitHub account currently logged in in the browser;
- name: `isa407-misconception-aware-paper-tutor`;
- visibility: **private** while coursework is active;
- default branch: `main`.

Secrets and third-party PDFs are excluded by `.gitignore`.

## Files uploaded

- all source code;
- README and project documentation;
- 40-question benchmark;
- processed page and chunk JSONL files;
- TF-IDF retrieval outputs;
- post-fix system outputs and judge outputs;
- pre-fix archive for transparency;
- report and presentation outlines;
- `prompts.md`;
- manual-review CSV template.

Not uploaded:

- `.env`;
- API keys;
- `__pycache__`;
- downloaded paper PDFs.

## First push

After GitHub authentication is available:

```bash
git remote add origin https://github.com/<username>/isa407-misconception-aware-paper-tutor.git
git push -u origin main
```

If the repository is created from GitHub first, use the exact URL shown by GitHub.

## Collaborator setup

Each teammate should clone the private repository and download the papers locally:

```bash
git clone https://github.com/<owner>/isa407-misconception-aware-paper-tutor.git
cd isa407-misconception-aware-paper-tutor
python -m pip install -r requirements.txt
python scripts/download_papers.py
python scripts/prepare_corpus.py
python scripts/validate_benchmark.py
```

The API key must be added locally through `.env` or environment variables. It must
never be committed.

## After upload

1. Add the three group members as repository collaborators.
2. Confirm everyone can clone and run `validate_benchmark.py`.
3. Two reviewers independently fill `data/manual_review/s3_annotation.csv`.
4. Run `scripts/compute_manual_agreement.py`.
5. Commit the completed annotation and agreement summary.
6. Write the individual report and slides.
7. Make a final `submission` commit before the deadline.
8. Export `group_name.zip` from the tested commit.

## Recommended branches

For the remaining work:

- `main`: stable, reviewed code and results;
- `annotation`: human validation updates;
- `report-assets`: figures and tables;
- `slides`: presentation files only.

Do not rewrite `main` history after the final submission commit.

## Current authentication note

The browser is logged in, but the command line has no GitHub credential. Use Git
Credential Manager or create the private repository in the web interface and then add
the local repository as a remote.

