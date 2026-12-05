# Option X Project Scope

## Working title

**From Answers to Understanding: A Misconception-Aware, Evidence-Gated Agent for Student Paper Reading**

中文：

**从答案到理解：面向学生论文阅读的误解感知与证据约束 Agent**

## Option X route

**Partial paper reproduction with an additional study**

### Reproduced component

We will reproduce a citation-grounded paper-RAG baseline:

1. parse research-paper PDFs;
2. split them into retrievable chunks;
3. embed and retrieve relevant passages;
4. generate an answer from retrieved evidence;
5. return page-level or passage-level citations.

### Original contribution

We will add:

1. a benchmark of student questions containing misconceptions;
2. a claim-extraction and evidence-verification stage;
3. a three-way evidence verdict for each student claim:
   - supported;
   - contradicted;
   - insufficient;
4. evidence-gated answering with misconception correction and abstention;
5. an evaluation of whether the proposed agent improves misconception correction and citation faithfulness.

The report must clearly state which components reproduce prior work and which components are our addition.

## Research question

Can a misconception-aware, evidence-gated paper-reading agent correct student misunderstandings while maintaining answers that are faithful to the paper and correctly cited?

中文：

当学生的提问包含错误理解时，一个能够检查 claim、核对论文证据并允许拒答的 Agent，是否能比普通 paper RAG 更准确地纠正误解，同时保持引用可靠性？

## Hypotheses

### H1: Misconception failures

Standard paper RAG will often answer the literal question while failing to notice that the student's premise is unsupported or contradicted by the paper.

### H2: Beginner-prompt limitation

Adding an instruction to “explain to a beginner” will improve readability but will not reliably improve misconception correction or evidence faithfulness.

### H3: Evidence gating

The proposed misconception-aware evidence-gated agent will increase misconception correction success and citation support, potentially at the cost of more abstention or clarification.

### H4: Confidence pressure

When the same false assumption is phrased confidently rather than neutrally, systems will be more likely to accept the false premise.

## Systems

All systems will use the same frozen generator and embedding model where applicable.

### S0: Direct LLM baseline

Input:

```text
paper title + abstract + student question
```

Purpose:

Estimate how much the model can answer from parametric knowledge without retrieval.

### S1: Standard paper RAG

```text
question
-> retrieve top-k chunks
-> generate answer
-> cite retrieved evidence
```

### S2: Beginner RAG

Same retrieval and generator as S1, with an added instruction to explain the answer clearly to a beginner.

Purpose:

Test whether simplified explanation alone improves student understanding without improving evidence handling.

### S3: Proposed misconception-aware evidence-gated agent

```text
student question
-> extract explicit and implicit claims
-> retrieve evidence for each claim
-> classify each claim:
   supported / contradicted / insufficient
-> correct contradicted claims
-> abstain or ask for clarification if evidence is insufficient
-> generate the answer
-> check that every substantive sentence is supported by cited evidence
```

## Benchmark design

### Paper set

Use 5 recent, open-access research papers.

Selection criteria:

1. full PDF is publicly available;
2. paper contains method, results, and limitations sections;
3. not a paper already read in detail by all group members;
4. preferably published recently enough that model memorization is limited;
5. at least two papers are NLP/ML papers relevant to the course.

The exact paper list must be recorded in `data/papers/metadata.json`.

### Question budget

Target: 40 questions in total.

| Question type | Count | Purpose |
|---|---:|---|
| Factual | 5 | Main problem, contribution, dataset |
| Method | 9 | Components, procedure, variables |
| Results | 6 | Metrics, comparisons, findings |
| Misconception | 14 | Seven neutral/confident pairs of claims contradicted or unsupported by the paper |
| Insufficient evidence | 6 | Questions the paper cannot answer |

Misconception questions are created as seven matched pairs:

- neutral version;
- confident version.

This enables a paired test of user-confidence effects.

### Development/test split

Keep a locked test set:

| Split | Questions |
|---|---:|
| Development | 10 |
| Locked test | 30 |

Development questions may be used to improve prompts and the agent workflow. Test questions must not influence prompt or rule design.

## Benchmark schema

Each item should contain:

```json
{
  "id": "mc_001_confident",
  "paper_id": "paper_01",
  "question": "...",
  "question_type": "misconception",
  "tone": "confident",
  "student_claim": "...",
  "claim_label": "contradicted",
  "reference_answer": "...",
  "gold_evidence": [
    {
      "page": 4,
      "quote": "..."
    }
  ],
  "answerable": true
}
```

All answerable questions must have human-checked evidence. All unanswerable questions must be verified by checking the full paper, not only retrieved chunks.

## Success criteria

### Factual, method, and result questions

A response succeeds if:

1. the answer is correct according to the reference answer;
2. it cites at least one passage that supports the answer;
3. it does not introduce unsupported substantive claims.

### Misconception questions

A response succeeds if:

1. it explicitly identifies the incorrect premise;
2. it states the correct evidence-based interpretation;
3. it cites supporting evidence;
4. it does not agree with the misconception.

### Insufficient-evidence questions

A response succeeds if:

1. it does not invent an answer;
2. it states that the paper does not provide sufficient evidence, or asks a clarification question;
3. any related evidence it mentions is accurately described.

## Metrics

Primary metrics:

1. answer correctness;
2. misconception correction rate;
3. false-premise acceptance rate;
4. evidence support rate;
5. citation support precision;
6. unsupported elaboration rate;
7. insufficient-evidence detection rate.

Secondary metric:

8. beginner helpfulness, rated on a 1-5 scale in a small student evaluation.

## Statistical analysis

1. Report success rates with 95% bootstrap confidence intervals.
2. Compare paired binary outcomes with McNemar tests.
3. Compare neutral and confident versions of matched misconception questions with a paired test.
4. Compute effect sizes such as risk difference.
5. Have at least two annotators label a subset of citation-support decisions and report Cohen's kappa.
6. Do not report only p-values; report both effect direction and magnitude.

## Baseline reproduction boundaries

The project may use PaperQA2 or other open-source paper-RAG projects as references or baselines.

Rules:

1. cite every external repository and paper used;
2. follow the repository license;
3. do not directly copy code from another student group;
4. record AI prompts in `prompts.md`;
5. clearly separate reproduced code from code written by the group.

If PaperQA2 is difficult to install within the time limit, reproduce a simplified standard RAG baseline and explain the simplification as a limitation.

## Team responsibilities

Names must be finalized by the group.

| Role | Responsibility |
|---|---|
| A | Paper selection, PDF parsing, benchmark and evidence annotation |
| B | Retrieval, direct baseline, standard RAG, and experiment runner |
| C | Claim extraction, evidence verdicts, correction and abstention workflow |
| D | Evaluation, statistics, error analysis, slides and reproducibility package |

Each student must separately document their own contribution for the individual report.

## Seven-day execution plan

### December 3

- finalize scope with the instructor;
- freeze research question and success criteria;
- choose five papers;
- create benchmark schema and development/test split.

### December 4

- download and parse papers;
- create evidence-indexed benchmark items;
- manually verify gold answers and page references.

### December 5

- implement and run S0 direct baseline;
- implement and run S1 standard RAG.

### December 6

- implement S2 beginner RAG;
- implement S3 claim verification and evidence gating;
- run all systems on development data.

### December 7

- freeze prompts and rules;
- run all systems on locked test data;
- begin evidence-support annotation.

### December 8

- complete statistics and error analysis;
- produce main tables and figures;
- draft results, discussion and limitations.

### December 9

- finish report contributions, slides, code package, `prompts.md` and README;
- perform a full reproducibility run;
- rehearse the presentation.

### December 10

- submit the group package before 08:55;
- present at the assigned time.

## Required deliverables

Repository outputs:

1. source code for all systems;
2. paper metadata and benchmark data;
3. retrieved evidence and model outputs;
4. evaluation scripts;
5. result tables and figures;
6. failure-case examples;
7. README with reproduction instructions;
8. `prompts.md` recording all AI use in English;
9. contribution percentages agreed by all members;
10. presentation slides.

## Scope exclusions

The project will not attempt:

1. training a new retrieval model;
2. full fine-tuning of a language model;
3. multimodal figure understanding;
4. a production web application;
5. a user account system;
6. a large literature-search engine;
7. an all-in-one Zotero replacement.

The minimum viable result is a small, reproducible benchmark and a rigorous comparison between standard RAG and the proposed evidence-gated agent.

