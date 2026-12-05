# GitHub Repository Workflow

## Repository status

The project is prepared as a standalone Git repository.

- local branch: `main`;
- GitHub repository:
  `https://github.com/Smiline678/isa407-misconception-aware-paper-tutor`;
- initial project upload completed;
- later commits add the evidence-alignment audit, strict RAG ablations, final report
  and final presentation;
- the working tree should remain clean after the final submission commit;
- the `main` branch is the public default branch.

Recommended repository:

- owner: the GitHub account currently logged in in the browser;
- name: `isa407-misconception-aware-paper-tutor`;
- visibility: **public**, as requested by the project owner;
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
- final 11-slide project presentation;
- ACL-style technical report source and compiled PDF;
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

Each teammate should clone the public repository and download the papers locally:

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

1. Optionally add the three group members as collaborators if they need direct push access.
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

## Authentication completed

Git Credential Manager authentication is now available for the command line.

The repository was created under the authenticated account, the existing `main`
branch was pushed successfully, and repository visibility was changed to public.

### Next work on GitHub

1. Group members can browse or clone the public repository without an invitation.
2. Add the other three group members as collaborators only if they need direct push access.
3. Complete the two-reviewer annotation independently.
4. Commit annotation results and agreement output.
5. Add report and slides branches or folders.
6. Tag the final tested commit before building `group_name.zip`.

### View versus edit access

- public repository: all group members can view, clone, and download;
- collaborator access: group members can push to branches directly;
- without collaborator access: group members can fork the repository and open pull requests.

