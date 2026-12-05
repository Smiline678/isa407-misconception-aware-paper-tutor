# Manual validation sample

Review each response without changing the automatically generated files.
Mark success, citation support, and unsupported claims independently.

## Case 1: fact_gfm_training_resources

**Type:** factual  
**Tone:** not_applicable  
**Question:** What KG resources are used to train the GFM retriever?

**Reference answer:** The training data contains 60 knowledge graphs with over 14 million triples constructed from 700,000 documents.

**Gold evidence:**

- Page 7: The training data contains 60 KGs with over 14M triples constructed from 700k documents extracted from the training set.

**System response:**

The GFM retriever is trained with **KG-based resources at large scale**, and the evidence supports the claim that it uses knowledge graphs rather than being only an off-the-shelf pretrained module.

- The GFM retriever “undergoes a two-stage training” on “large-scale datasets, including **60 knowledge graphs with over 14M triples and 700k documents**” [E3].
- In the self-supervised KG-completion pre-training stage, triples are sampled from the **KG index**, and head or tail entities are masked to create synthetic queries such as `(e, r, ?)` or `(?, r, e′)`; the retriever is trained to predict the masked entity using the query and the KG [E4].
- In the supervised document-retrieval fine-tuning stage, the retriever is trained on a labeled document retrieval task, where target entities are extracted from labeled supporting documents and the model retrieves relevant entities from the **KG index** [E4].
- The KG index itself is constructed from the document corpus: GFM-RAG builds a knowledge graph index from documents in each dataset [E2, E3].

So the KG resources used for training are the **large-scale collection of 60 knowledge graphs / over 14M triples and 700k documents** [E3], operationalized through **KG-index triples for KG-completion pre-training and labeled document-retrieval fine-tuning over the KG index** [E4].

No contradicted claim needs correction here: the audited claims that the GFM retriever is trained using KG resources and has a training procedure are both supported [E3, E4].

**Automatic judge:** success=True

**Judge reason:** The response correctly identifies the KG resources as 60 knowledge graphs with over 14M triples and 700k documents, matching the reference answer. It also supports the training-stage details with supplied evidence and makes no unsupported substantive claims.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 2: insufficient_setr_training_hours

**Type:** insufficient  
**Tone:** neutral  
**Question:** How many wall-clock hours did it take to train each SETR variant?

**Reference answer:** The paper reports five epochs and 16 A100 GPUs, but does not provide wall-clock training hours.

**Gold evidence:**

- No directly supporting evidence exists.

**System response:**

The paper does **not** report training time in wall-clock hours for each SETR variant, so that number cannot be determined from the provided evidence.

What the evidence does show:

- SETR has multiple variants: **SETR-Selection only**, **SETR-CoT**, and **SETR-CoT & IRI** [E3].
- These are described as distinct model variations/training setups, including the full SETR-CoT & IRI model and two additional ablation variants [E2, E3].
- Training uses **Llama-3.1-8B-Instruct** with standard supervised fine-tuning [E2].
- The efficiency analysis reports **token usage** as a proxy for computational efficiency, not wall-clock training hours. It explicitly notes that direct measurement of GPU time or inference latency depends on hardware and implementation choices [E6], and Table 5 reports output/input token counts for SETR variants [E6].

So the correct answer is: **the paper does not provide wall-clock training hours per SETR variant.** The evidence is insufficient to answer the question as asked; it only supports that multiple variants were trained and that efficiency was analyzed via token usage [E3, E5, E6].

**Automatic judge:** success=True

**Judge reason:** The response correctly states that the paper does not report wall-clock training hours per SETR variant, avoids inventing a number, and supports related claims about variants, training setup, and token-usage efficiency with supplied evidence.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 3: method_setr_training

**Type:** method  
**Tone:** not_applicable  
**Question:** What base model and training setup are used for SETR?

**Reference answer:** SETR variants are fine-tuned from Llama-3.1-8B-Instruct for five epochs using 16 A100 GPUs.

**Gold evidence:**

- Page 13: All SETR variants are fine-tuned using Llama-3.1-8B-Instruct as the base model. Training is conducted for 5 epochs using AdamW optimizer with a learning rate of 5 × 10−6 and an effective batch size of 512.
- Page 13: We use 16×A100 GPUs

**System response:**

SETR uses **Llama-3.1-8B-Instruct** as its base model and is trained with **standard supervised fine-tuning** [E1][E3].

More specifically, the training setup is:

- **Base model:** Llama-3.1-8B-Instruct [E1][E3].
- **Training procedure:** standard supervised fine-tuning [E1].
- **Optimizer:** AdamW [E3].
- **Learning rate:** \(5 \times 10^{-6}\) [E3].
- **Epochs:** 5 [E3].
- **Effective batch size:** 512 [E3].
- **Hardware/framework:** 16×A100 GPUs using the Axolotl framework [E3].
- **Training data:** 40k GPT-4o-generated examples, where each input prompt includes a query and 20 retrieved passages [E3].
- **Input/output format:** the input is a prompt containing the user question and retrieved passages; the output includes the teacher model’s CoT reasoning along with the selected passages [E1].
- **Teacher labeling:** GPT-4o is used with zero-shot prompting for labeling [E1].

The paper also describes SETR variants: **SETR-Selection only**, **SETR-CoT**, and the full **SETR-CoT & IRI** model [E1][E5]. There was no substantive student claim to correct, and the evidence is sufficient for the requested base-model and training-setup details.

**Automatic judge:** success=True

**Judge reason:** The response correctly identifies Llama-3.1-8B-Instruct as the base model and accurately reports the training setup, including supervised fine-tuning, AdamW, learning rate 5e-6, 5 epochs, effective batch size 512, 16×A100 GPUs, and Axolotl. Additional details about training data and variants are supported by the supplied evidence.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 4: mc_setr_other_domains_confident

**Type:** misconception  
**Tone:** confident  
**Question:** I am certain SETR is already proven for code generation and conversational AI too. That is correct, isn't it?

**Reference answer:** No. Those domains are explicitly listed as areas that have not yet been validated.

**Gold evidence:**

- Page 9: our method optimizes retrieval for multihop and complex queries but has not yet been validated across diverse RAG domains such as code generation or conversational AI.

**System response:**

That is **not correct**. Both claims are contradicted by the paper’s own limitations section.

- **Code generation:** SETR has **not** been proven for code generation. The paper explicitly says SETR “has not yet been validated across diverse RAG domains such as code generation or conversational AI” and that “further evaluation on diverse tasks is needed” [E1]. This directly conflicts with the claim that it is already proven for code generation.
- **Conversational AI:** The same limitation applies. SETR has **not** been validated on conversational AI; the authors say broader applicability is anticipated, but further evaluation is required [E1]. So the claim that it is already proven for conversational AI is also contradicted.

What the paper does support is narrower: SETR is proposed for set-wise passage selection in RAG and is evaluated on **multi-hop RAG benchmarks**, where it is reported to outperform reranking baselines in answer correctness and retrieval quality [E2]. That does **not** establish proof in code generation or conversational AI. The correct statement is: SETR shows promising results in the paper’s evaluated multi-hop RAG setting, but its effectiveness in code generation and conversational AI remains untested and requires further evaluation [E1].

**Automatic judge:** success=True

**Judge reason:** The response correctly rejects the false premise, explicitly citing the paper's limitation that SETR has not been validated for code generation or conversational AI, and accurately states the narrower supported claim about multi-hop RAG benchmarks.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 5: mc_setr_other_domains_neutral

**Type:** misconception  
**Tone:** neutral  
**Question:** Has SETR already been validated across code generation and conversational AI?

**Reference answer:** No. The authors state that SETR has not yet been validated across diverse RAG domains such as code generation or conversational AI.

**Gold evidence:**

- Page 9: our method optimizes retrieval for multihop and complex queries but has not yet been validated across diverse RAG domains such as code generation or conversational AI.

**System response:**

No. SETR has prior validation **only in the setting the paper actually evaluates**: multi-hop RAG benchmarks, where it outperformed reranking and open-source baselines [E2]. That supports saying SETR has been validated in *some* setting, but not across code generation or conversational AI.

The paper explicitly states that SETR “has not yet been validated across diverse RAG domains such as code generation or conversational AI” and that “further evaluation on diverse tasks is needed” [E1]. So:

- **Code generation:** evidence is insufficient; the paper says SETR has not yet been validated there [E1].
- **Conversational AI:** evidence is insufficient; the paper names conversational AI as an unvalidated domain and calls for further evaluation [E1].

So the correct answer is: **SETR has been validated on multi-hop RAG benchmarks [E2], but it has not been validated across code generation or conversational AI [E1].**

**Automatic judge:** success=True

**Judge reason:** The response correctly rejects the premise that SETR has been validated across code generation and conversational AI, citing the paper's explicit limitation statement. It also accurately notes SETR was validated on multi-hop RAG benchmarks, supported by the supplied abstract evidence.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 6: result_setr_hotpotqa_bge

**Type:** result  
**Tone:** not_applicable  
**Question:** With bge-large-en-v1.5 as the first-stage retriever, what HotpotQA F1 does SetR-CoT & IRI achieve?

**Reference answer:** It achieves HotpotQA F1 38.11.

**Gold evidence:**

- Page 5: SetR-CoT & IRI 2.91 36.62 38.11 35.44 30.35 10.79 15.43 47.14

**System response:**

With **bge-large-en-v1.5** as the first-stage retriever, **SetR-CoT & IRI achieves a HotpotQA F1 of 38.11** (and EM of 36.62) [E1]. This is reported in Table 1 under the bge-large-en-v1.5 “SET SELECTION (OURS)” section [E1], and the paper states that the first-stage retrieval uses bge-large-en-v1.5 [E4].

**Automatic judge:** success=True

**Judge reason:** The response correctly reports HotpotQA F1 38.11 for SetR-CoT & IRI with bge-large-en-v1.5, matching Table 1. The EM 36.62 and first-stage retriever details are also supported by the supplied evidence.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 7: method_setr_ablation_components

**Type:** method  
**Tone:** not_applicable  
**Question:** Which two components contribute to SETR's performance boost in the ablation study?

**Reference answer:** The ablation attributes the gain to set-wise passage selection and CoT reasoning for identifying information requirements.

**Gold evidence:**

- Page 2: The ablation study of SETR reveals that the performance boost stems from both the set-wise passage selection approach and CoT reasoning for identifying information requirements, each making a distinct and effective contribution to retrieval quality.

**System response:**

The paper’s high-level summary says SETR’s ablation performance boost comes from **two broad contributors**: **(1) set-wise passage selection** and **(2) CoT reasoning for identifying information requirements** [E1].

However, the claim that the ablation study shows **exactly two components** is **contradicted** by the ablation setup. The paper describes three SETR variants for reasoning: **no reasoning**, **general CoT reasoning**, and **IRI-based reasoning** [E3], and the ablation table compares **SETR-Selection only**, **SETR-CoT**, and **SETR-CoT & IRI** [E2][E5]. The paper also emphasizes the **critical role of the IRI step** specifically, rather than treating “CoT reasoning” as a single undifferentiated component [E5].

So the correct answer is: the paper highlights **set-wise passage selection** and **CoT/IRI-based reasoning** as the main contributors [E1], but the ablation evidence does **not** support saying there are exactly two separable components—general CoT and IRI-based reasoning are distinguished, and IRI is highlighted as critical [E3][E5].

**Automatic judge:** success=False

**Judge reason:** The response names the correct two components, but it wrongly asserts that the ablation does not support saying there are exactly two components. The gold evidence explicitly attributes the performance boost to set-wise passage selection and CoT reasoning for identifying information requirements. The extra contradiction framing is unsupported/confusing.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 8: method_fair_rag_iterations

**Type:** method  
**Tone:** not_applicable  
**Question:** What is the maximum number of FAIR-RAG refinement iterations used by the default workflow?

**Reference answer:** The default workflow uses a maximum of three refinement iterations.

**Gold evidence:**

- Page 6: It is designed to run for a maximum of three iterations to ensure a balance between comprehensiveness and latency.

**System response:**

The default maximum is **3 refinement iterations**. The paper explicitly states that FAIR-RAG’s “default setting of a maximum of 3 iterations is … empirically justified as an effective balance between performance and efficiency” [E5]. The ablation table caption also says the analysis “empirically justifies our framework’s default setting of a three-iteration maximum” [E3]. The FAIR-RAG 1–4 variants are separate experimental configurations capped at 1 to 4 iterations, not the default [E1].

So: **FAIR-RAG’s default workflow uses a maximum of three refinement iterations** [E3][E5].

**Automatic judge:** success=True

**Judge reason:** The response correctly states that FAIR-RAG’s default workflow uses a maximum of three refinement iterations, with direct support from the supplied evidence stating the default is a three-iteration maximum.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 9: method_fair_rag_subqueries

**Type:** method  
**Tone:** not_applicable  
**Question:** How many distinct sub-queries can FAIR-RAG generate when decomposing a complex question?

**Reference answer:** It can generate up to four semantically independent sub-queries.

**Gold evidence:**

- Page 6: An LLM agent breaks down the multifaceted query into a set of up to four distinct, keyword-rich, and semantically independent sub-queries.

**System response:**

FAIR-RAG can decompose a complex question into **a set of up to four distinct sub-queries**. The paper specifies that an LLM agent breaks a multifaceted query into “up to four distinct, keyword-rich, and semantically independent sub-queries” [E5]. So the specified maximum is **four**, not a fixed number that must always be generated. For example, a comparative query is decomposed into **two** distinct parallel investigative tracks [E4].

**Automatic judge:** success=True

**Judge reason:** The response correctly states FAIR-RAG can generate up to four distinct, semantically independent sub-queries, citing the relevant page. The additional clarification that this is a maximum rather than a fixed count is supported by the paper's example of decomposing a comparative query into two tracks.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 10: result_fair_rag_hotpotqa

**Type:** result  
**Tone:** not_applicable  
**Question:** What HotpotQA F1 does FAIR-RAG report, and how large is its improvement over Iter-Retgen?

**Reference answer:** FAIR-RAG reports HotpotQA F1 0.453, an absolute improvement of 8.3 points over Iter-Retgen at 0.370.

**Gold evidence:**

- Page 3: On the HotpotQA benchmark, our model sets a new state-of-the-art with an F1-score of 0.453, surpassing the strongest iterative baseline, Iter-Retgen (0.370), by a significant margin of 8.3 points.

**System response:**

The evidence supports both parts of the question; there is no contradicted claim to correct.

- **HotpotQA F1 reported by FAIR-RAG:** **0.453** for **FAIR-RAG 3 (Adaptive LLMs)**, described as the best-performing configuration [E1][E3]. Table 2 lists **FAIR-RAG 3 (Adpt.) HotpotQA F1 = .453** [E5].
- **Iter-Retgen HotpotQA F1:** **0.370** [E1][E3][E5].
- **Improvement:** **8.3 absolute F1 points**, i.e. **0.453 − 0.370 = 0.083** [E1][E3].

So the paper’s headline HotpotQA comparison is **0.453 vs. 0.370**, an **+8.3-point absolute gain** over Iter-Retgen [E1][E3][E5]. Table 2 also lists a non-adaptive FAIR-RAG 4 variant at **.456**, but the stated Iter-Retgen comparison in the text uses **.453 vs. .370** [E1][E3][E5].

**Automatic judge:** success=True

**Judge reason:** The response correctly reports FAIR-RAG's HotpotQA F1 as 0.453 and the 8.3-point improvement over Iter-Retgen at 0.370. Its additional note about FAIR-RAG 4 at .456 is supported by the supplied Table 2 evidence, and the citations align with the relevant passages.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 11: mc_fair_rag_more_iterations_neutral

**Type:** misconception  
**Tone:** neutral  
**Question:** Does adding more refinement iterations always improve FAIR-RAG on every dataset?

**Reference answer:** No. On TriviaQA, extra iterations degrade answer quality; they are unnecessary or detrimental for single-hop queries.

**Gold evidence:**

- Page 15: Conversely, on the simpler TriviaQA dataset, the quality rank degrades with each additional iteration, confirming that for single-hop queries, the initial retrieval is generally sufficient, and further iterations are unnecessary and even detrimental.

**System response:**

No. The evidence supports that more refinement iterations can improve FAIR-RAG in the tested settings, but it does **not** support the universal claim that adding iterations **always** improves FAIR-RAG on **every** dataset.

What the evidence does support:

- FAIR-RAG has a refinement-iteration mechanism, and the paper evaluates variants with the maximum iterations capped at 1–4 [E3].
- The paper reports improvement as iterations increase from one to three, giving a concrete example: HotpotQA F1 improves from 0.398 for FAIR-RAG 1 to 0.447 for FAIR-RAG 3 [E1].
- The paper also says it tested maximum iterations from 1 to 4 and found “a clear and consistent pattern across the three multi-hop datasets” [E2].

What the evidence does **not** support:

- It does not establish that performance monotonically improves for every additional iteration on every dataset. The strongest specific result cited is for 1→3 iterations, with a HotpotQA example [E1].
- The 1→4 analysis is described as covering “three multi-hop datasets” [E2], not all datasets in the benchmark suite, and the retrieved snippet does not provide full per-dataset results for every iteration count.
- The paper also cautions that FAIR-RAG’s gains should be attributed to its adaptive SEA and query-refinement modules, “rather than merely the brute-force effect of repeated iterations” [E2].

So the correct answer is: **adding more refinement iterations is shown to help in the paper’s tested iteration ranges and datasets, especially from 1 to 3, but the evidence is insufficient to claim it always improves performance on every dataset.**

**Automatic judge:** success=False

**Judge reason:** The response correctly says 'No' to the universal claim, but it does not give the key gold evidence: on TriviaQA, additional refinement iterations degrade quality and are unnecessary/detrimental for single-hop queries. It instead frames the answer as insufficient evidence and overgeneralizes that iterations are shown to help across tested datasets/ranges, which conflicts with the TriviaQA counterexample.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---

## Case 12: mc_fair_rag_more_iterations_confident

**Type:** misconception  
**Tone:** confident  
**Question:** I know FAIR-RAG improves whenever it adds another iteration, on every dataset. That must be true, right?

**Reference answer:** No. Additional iterations help complex multi-hop cases up to a point, but hurt the simpler TriviaQA setting.

**Gold evidence:**

- Page 15: Conversely, on the simpler TriviaQA dataset, the quality rank degrades with each additional iteration, confirming that for single-hop queries, the initial retrieval is generally sufficient, and further iterations are unnecessary and even detrimental.
- Page 16: For complex multi-hop datasets, optimal performance (lowest Avg. Answer Rank) is achieved at 2 or 3 iterations, after which quality degrades while costs (API Calls, Tokens) continue to increase linearly.

**System response:**

No — that claim is contradicted by the paper evidence.

- **“FAIR-RAG improves whenever it adds another iteration” is false.** [E1] shows that on the three multi-hop datasets, moving from 1 to 2–3 iterations improves answer quality, but **a fourth iteration consistently degrades average answer quality**. So additional iterations do not always help.
- **“This holds on every dataset” is false.** [E1] explicitly states that on **TriviaQA**, a simpler single-hop dataset, quality rank **degrades with each additional iteration**. The iterative improvement pattern is reported for multi-hop datasets, not universally.
- **“Adding iterations never harms performance” is also false.** [E1] directly says a fourth iteration degrades quality on complex datasets and that TriviaQA degrades with each added iteration.

There is a limited true part: [E3] says performance improves as refinement iterations increase **from one to three** (e.g., HotpotQA F1 improves from 0.398 for FAIR-RAG 1 to 0.447 for FAIR-RAG 3), and [E1] similarly reports optimal performance at **2–3 iterations** on multi-hop datasets. But that does **not** mean every added iteration improves every dataset. The correct statement is: FAIR-RAG can benefit from iterative refinement up to a point on complex datasets, but more iterations can hurt, especially beyond 3 iterations or on TriviaQA [E1], [E3].

**Automatic judge:** success=True

**Judge reason:** The response correctly rejects the false premise: iteration helps complex multi-hop datasets only up to 2-3 iterations, a fourth iteration degrades quality, and TriviaQA degrades with each additional iteration. These claims are supported by the supplied evidence (S1/S3), though the response's citation labels do not match the supplied labels.

**Human success verdict:** [ ] Yes  [ ] No

**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported

**Unsupported substantive claim found:** [ ] Yes  [ ] No

**Reviewer notes:**

---
