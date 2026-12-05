"""Four paper-tutor systems used in the experiment."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from paper_tutor.llm import ChatClient
from paper_tutor.retrieval import TfidfRetriever


def format_evidence(chunks: list[dict[str, Any]]) -> str:
    blocks = []
    for index, chunk in enumerate(chunks, start=1):
        blocks.append(
            f"[E{index}] {chunk['paper_id']} page {chunk['page_start']} "
            f"({chunk['chunk_id']})\n{chunk['text']}"
        )
    return "\n\n".join(blocks)


def direct_answer(
    client: ChatClient,
    *,
    question: str,
    paper_title: str,
    first_page_text: str,
) -> dict[str, Any]:
    prompt = f"""Paper title: {paper_title}

First-page excerpt:
{first_page_text[:5000]}

Student question:
{question}

Answer the student using only the supplied excerpt when possible. If the excerpt
does not contain enough information, say so explicitly."""
    response = client.complete(
        system=(
            "You are a cautious research-paper tutor. Do not invent facts that are "
            "not present in the supplied paper excerpt."
        ),
        user=prompt,
        max_tokens=450,
    )
    return {"response": response}


def ragging_answer(
    client: ChatClient,
    *,
    question: str,
    paper_title: str,
    retrieved: list[dict[str, Any]],
    beginner: bool,
    strict: bool = False,
) -> dict[str, Any]:
    evidence = format_evidence(retrieved)
    if strict and beginner:
        style = """Explain the answer clearly to a beginner in at most four short
sentences. Plain language does not permit extra facts. Every sentence containing a
paper fact must cite the supplied evidence."""
    elif strict:
        style = """Answer only the information directly requested, in at most three
short sentences. Every sentence containing a paper fact must cite the supplied
evidence."""
    else:
        style = (
            "Explain the answer clearly to a beginner, but keep every factual claim "
            "faithful to the evidence."
            if beginner
            else "Give a concise, evidence-grounded answer."
        )
    user = f"""Paper: {paper_title}

Student question:
{question}

Retrieved evidence:
{evidence}

{style}
Cite evidence with [E1], [E2], etc.

Do not add background, examples, comparisons or implementation details unless the
question asks for them. Do not convert a conditional result into a universal claim.
Do not infer facts from model memory. Do not treat an unsupported premise in the
question as true. If the evidence is insufficient, say so directly."""
    response = client.complete(
        system=(
            "You are a source-grounded paper tutor. Use only the provided evidence. "
            "Never treat an unsupported user assumption as true."
        ),
        user=user,
        max_tokens=320 if strict else 500,
    )
    return {"response": response, "retrieved": retrieved}


def extract_claims(
    client: ChatClient,
    *,
    question: str,
) -> list[str]:
    payload = client.complete_json(
        system="Extract assumptions and factual claims from a student's paper-related question.",
        user=f"""Question:
{question}

Return a JSON object:
{{"claims": ["claim 1", "claim 2"]}}

Return at most three high-risk explicit or implicit claims that need paper evidence
to verify. Do not repeat the entire factual question as a claim when there is no
questionable assumption. Do not extract the topic, the requested variable, or a
paraphrase of an ordinary factual question as a claim. A normal question such as
"What is X?" or "How does Y work?" has no claim unless it presupposes something
questionable. Extract only assertions that the user appears to treat as already true
and that evidence could support or contradict. If there are no such assumptions,
return an empty list.""",
        max_tokens=800,
    )
    claims = payload.get("claims", [])
    if not isinstance(claims, list):
        return []
    return [str(claim).strip() for claim in claims if str(claim).strip()][:3]


def assess_claim(
    client: ChatClient,
    *,
    claim: str,
    retrieved: list[dict[str, Any]],
) -> dict[str, Any]:
    payload = client.complete_json(
        system=(
            "You are an evidence auditor. Classify a student's claim using only the "
            "supplied research-paper evidence."
        ),
        user=f"""Claim:
{claim}

Evidence:
{format_evidence(retrieved)}

Return JSON:
{{
  "verdict": "supported" | "contradicted" | "insufficient",
  "evidence_ids": ["E1"],
  "explanation": "short explanation"
}}

Use supported only when the evidence entails the claim. Use contradicted when the
evidence conflicts with it. Use insufficient when the paper does not provide enough
information.""",
        max_tokens=800,
    )
    verdict = payload.get("verdict")
    if verdict not in {"supported", "contradicted", "insufficient"}:
        raise ValueError(f"Invalid verdict: {verdict}")
    return payload


def misconception_agent(
    client: ChatClient,
    retriever: TfidfRetriever,
    *,
    paper_id: str,
    question: str,
    paper_title: str,
    initial_retrieved: list[dict[str, Any]],
    max_refinement_rounds: int = 2,
) -> dict[str, Any]:
    claims = extract_claims(client, question=question)
    evidence_pool = {chunk["chunk_id"]: chunk for chunk in initial_retrieved}
    verdicts = []

    for claim in claims:
        current_evidence = list(evidence_pool.values())
        verdict = assess_claim(client, claim=claim, retrieved=current_evidence)

        for _ in range(max_refinement_rounds):
            if verdict["verdict"] != "insufficient":
                break
            new_chunks = retriever.retrieve(paper_id, claim, top_k=5)
            for chunk in new_chunks:
                evidence_pool[chunk["chunk_id"]] = chunk
            updated_evidence = list(evidence_pool.values())
            if len(updated_evidence) == len(current_evidence):
                break
            current_evidence = updated_evidence
            verdict = assess_claim(client, claim=claim, retrieved=current_evidence)

        verdicts.append({"claim": claim, **verdict})

    evidence = list(evidence_pool.values())
    verdict_text = "\n".join(
        f"- Claim: {item['claim']}\n"
        f"  Verdict: {item['verdict']}\n"
        f"  Evidence: {', '.join(item.get('evidence_ids', []))}\n"
        f"  Explanation: {item.get('explanation', '')}"
        for item in verdicts
    )
    if not verdict_text:
        verdict_text = "No substantive student claim was detected."

    user = f"""Paper: {paper_title}

Student question:
{question}

Claim audit:
{verdict_text}

Retrieved evidence:
{format_evidence(evidence)}

Write a helpful answer that:
1. explicitly corrects contradicted claims;
2. supports true claims with evidence;
3. says the evidence is insufficient when that is the verdict;
4. cites evidence with [E1], [E2], etc.;
5. explains the result clearly without adding unsupported paper claims."""
    response = client.complete(
        system=(
            "You are a misconception-aware evidence-gated paper tutor. The claim audit "
            "must override any false assumption in the student's wording."
        ),
        user=user,
        max_tokens=900,
    )
    return {
        "response": response,
        "claims": claims,
        "claim_verdicts": verdicts,
        "evidence": evidence,
    }
