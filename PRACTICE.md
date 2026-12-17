# Sample notes for testing only

These original examples are independent of the assigned transcripts.

## A · Policy lookup
Retrieval-augmented generation (RAG) retrieves relevant information from an external collection and includes it in the context used to generate a response. Retrieval does not retrain the model. A policy assistant could retrieve the current travel policy before answering a reimbursement question. An obsolete policy can yield a plausible but outdated answer. Inspect the retrieved passage and effective date to distinguish a retrieval issue from an answer that contradicts the supplied evidence. Test using known cases and check both retrieval of the applicable policy and correctness of the final decision.

## B · Invoice review
A deterministic rule gives the same result for fixed inputs and settings. A language model can interpret varied invoice descriptions but can make mistakes. A firm might use the model to propose a category and enforce a fixed approval threshold in code. If an invoice is misread, a correct rule can still produce a wrong decision. Compare extracted fields with verified invoices before inspecting the rule. Test amounts below, at and above the threshold and measure missed referrals using known outcomes.

## C · Reporting
A hallucination is plausible generated content that is false or unsupported. A fluent financial summary may invent a reason for a fall in sales. A sales ledger can establish the size of the decline without establishing its cause. Compare claims against the actual records, separate hypotheses from verified findings and flag missing evidence. Evaluate the share of factual claims supported by the records on a sample of reports.
