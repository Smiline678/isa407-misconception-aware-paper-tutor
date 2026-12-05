# 10-Minute Presentation Outline

> Historical planning outline. The current deliverable is
> `presentation/output/ISA407_Group_Project_Slides_final.pptx`, which uses the
> evidence-aligned results in `RESULTS.md`. The old S3 advantage listed below is not
> the current conclusion.

## Slide 1: Problem

Paper RAG often answers a student's question even when the question contains a wrong
assumption.

Example:

- evidence: improvement only under one condition;
- student: asks why it works on every dataset;
- correct tutor: first rejects the universal claim.

## Slide 2: Research Question

Can a claim-aware evidence-gated agent correct student misconceptions while preserving
citation faithfulness?

## Slide 3: Prior Work

- PaperQA2;
- standard RAG;
- adaptive/self-reflective RAG;
- paper-reading assistants.

Our gap: student misconception correction and controlled abstention.

## Slide 4: Benchmark

- five recent papers;
- 10 development and 30 locked-test questions;
- seven neutral/confident misconception pairs;
- page-grounded gold evidence.

## Slide 5: Systems

S0 direct LLM; S1 standard RAG; S2 beginner RAG; S3 claim verification and evidence
gating.

## Slide 6: Agent Workflow

extract claims -> retrieve -> supported/contradicted/insufficient -> refine -> answer
or abstain -> cite.

## Slide 7: Main Results

S0 30.0%; S1 23.3%; S2 16.7%; S3 93.3%.

S1 vs S3: +70.0 pp, McNemar p = 9.54e-7.

## Slide 8: Evidence Quality

S3 citation support 0.968 and unsupported-claim rate 6.7%.

S1/S2 often have high answer correctness but low complete-rubric success because they
add unsupported claims or fail to abstain.

## Slide 9: Error Analysis

- missed TriviaQA counterexample;
- SETR table alignment;
- ambiguous ablation reference answer.

## Slide 10: Limitations and Next Steps

- independent human review;
- table-aware retrieval;
- multiple seeds and generators;
- larger held-out benchmark.

