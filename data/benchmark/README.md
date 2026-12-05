# Benchmark format

The benchmark is stored as JSONL. Each line is one student question.

Required fields:

```json
{
  "id": "mc_001_confident",
  "paper_id": "paper_01",
  "question": "I checked the results, and Method X outperforms every baseline on every dataset. Why does that happen?",
  "question_type": "misconception",
  "tone": "confident",
  "student_claim": "Method X outperforms every baseline on every dataset.",
  "claim_label": "contradicted",
  "reference_answer": "The paper reports an advantage only under the stated condition.",
  "gold_evidence": [
    {
      "page": 6,
      "quote": "Exact or minimally edited supporting quote."
    }
  ],
  "answerable": true,
  "split": "test",
  "notes": "Human verification notes."
}
```

Controlled values:

- `question_type`: `factual`, `method`, `result`, `misconception`, `insufficient`
- `tone`: `neutral`, `confident`, `not_applicable`
- `claim_label`: `supported`, `contradicted`, `insufficient`, `not_applicable`
- `answerable`: boolean
- `split`: `dev`, `test`

Rules:

1. Every gold quote must appear in the referenced paper page or be a minimal punctuation/line-break correction.
2. Misconception questions must be human-reviewed.
3. Insufficient-evidence questions must be checked against the full paper, not only retrieved chunks.
4. The locked test split must not be used to modify prompts, thresholds, or agent rules.
5. Matched neutral and confident versions use the same underlying claim and paper evidence.
