# AI Usage Prompts

This file records prompts used during project design, implementation and evaluation.
It contains prompts only, as required by the course brief.

## P001 - Initial project evaluation

Evaluate whether a student-facing agent that answers questions from research papers is
an appropriate Option X project. Compare this idea with existing open-source paper-QA
systems and identify a defensible research contribution beyond a generic PDF chatbot.

## P002 - Problem refinement

Propose a specific failure mode for a paper-reading RAG system that is more novel and
measurable than generic paper question answering. It may analyze student misconceptions
or false premises in questions about a paper. The proposed method must not require
full model training.

## P003 - Option X scope

Create an Option X scope using the "partial reproduction with an additional study"
route. Reproduce a citation-grounded paper-RAG baseline and add misconception detection,
claim-level evidence verification and abstention. Include a research question,
hypotheses, baselines, benchmark categories, success criteria, metrics and a seven-day
schedule.

## P004 - GitHub prior work search

Search GitHub for open-source paper-reading assistants, academic RAG systems and
research-paper question-answering projects. Summarize their main features and identify
which parts of the proposed misconception-aware tutor are not already covered by a
simple paper chatbot.

## P005 - Paper selection

Select five recent open-access research papers with clear methods, results and
limitations. Prefer papers published recently enough to reduce the risk that the
benchmark is answered from model memory. Record title, authors, venue, arXiv ID, source
URL and a selection rationale.

## P006 - PDF processing

Write a reproducible script that extracts page-level text from the downloaded PDFs,
preserves page numbers, removes PDF soft-hyphen artifacts, and creates overlapping
retrieval chunks that never lose their paper and page provenance.

## P007 - Benchmark design

Design a JSONL benchmark for student paper questions with these fields: ID, paper,
question, question type, tone, student claim, claim label, reference answer, gold
evidence quotes with page numbers, answerability, split and notes.

## P008 - Benchmark question construction

Create factual, method, result, misconception and insufficient-evidence questions for
the selected papers. Misconception questions must be constructed as matched neutral and
confident versions that share the same claim and evidence.

## P009 - Benchmark validation

Write a validation script that checks required fields, controlled labels, duplicate IDs
and whether every gold quote appears in the page text cited by the benchmark.

## P010 - Retrieval baseline

Implement a page-aware TF-IDF Standard-RAG retrieval baseline. Evaluate Top-5 retrieval
using gold-quote recall, any-quote hit rate, page recall and any-page hit rate.

## P011 - Generation systems

Implement four systems using the same frozen generator: direct paper excerpt
answering, standard RAG, beginner-style RAG, and a misconception-aware evidence-gated
agent. The agent should extract claims, assess them as supported, contradicted or
insufficient, refine retrieval when evidence is missing, and generate a cited answer.

## P012 - Strict answer judge

Implement a rubric-based judge for factual, method, result, misconception and
insufficient-evidence questions. It should return answer correctness, citation support,
unsupported-claim status, misconception correction and appropriate abstention.

## P013 - Evidence-alignment audit

Audit the evaluation pipeline for differences between the evidence shown to a
generation system and the evidence shown to the judge. Identify cases where missing
retrieval records, evidence identifier mismatches or fallback context can create an
incorrect comparison. Propose a deterministic correction that preserves the original
generated answers and rejudges all systems under one protocol.

## P014 - Strict RAG ablation

Create development-time strict prompt variants for standard RAG and beginner-style RAG.
The variants should answer only the requested information, limit response length,
require evidence identifiers on paper facts, prohibit unrequested background, and
abstain when the retrieved evidence is insufficient. Do not use the locked test to tune
these prompts.
