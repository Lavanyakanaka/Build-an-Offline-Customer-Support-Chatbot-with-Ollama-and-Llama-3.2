# Offline Customer Support Chatbot Evaluation Report

## 1) Introduction

This project evaluates whether a fully local LLM setup (Ollama + `llama3.2:3b`) is viable for basic e-commerce customer support, while comparing zero-shot and one-shot prompting quality. The core objective is privacy-preserving support automation with no external API calls.

## 2) Methodology

### System Setup

- Model server: Ollama local API at `http://localhost:11434/api/generate`
- Model: `llama3.2:3b`
- Client: `chatbot.py` using `requests`
- Prompt templates:
  - `prompts/zero_shot_template.txt`
  - `prompts/one_shot_template.txt` (exactly one hardcoded query-response example)

### Query Design

- 20 Ubuntu-style support issues were adapted into 20 e-commerce customer queries.
- For each query, two responses were generated:
  1. Zero-shot
  2. One-shot

Total evaluated responses: 40.

### Scoring Rubric (Manual)

Each response was scored from 1 to 5 on:

- **Relevance**: How directly it answers the customer query.
- **Coherence**: Clarity, grammar, and readability.
- **Helpfulness**: Actionability and practical usefulness.

All scored outputs are logged in `eval/results.md`.

## 3) Results and Analysis

### Quantitative Summary

Average scores by prompting method:

| Prompting Method | Relevance | Coherence | Helpfulness | Overall Average |
| --- | ---: | ---: | ---: | ---: |
| Zero-Shot | 4.10 | 4.90 | 3.60 | 4.20 |
| One-Shot | 3.80 | 4.90 | 3.25 | 3.98 |

### Observed Patterns

1. **Coherence was consistently high for both methods**.
	- Both prompting styles produced fluent, polite responses most of the time.

2. **Zero-shot was slightly stronger overall in this run**.
	- It had higher averages on Relevance and Helpfulness.
	- The one-shot example improved tone consistency but occasionally over-constrained behavior.

3. **One-shot occasionally introduced brittle or off-target assumptions**.
	- Query 5 (shipping address update): one-shot suggested editing via order history, which was less relevant to a pre-checkout address update.
	- Query 14 (store credit issue): one-shot shifted to promo-code rules, reducing relevance/helpfulness.
	- Query 15 (size/color rollback): one-shot stayed vague and non-actionable.

4. **Strong response examples**.
	- Query 2 (order tracking): both methods were highly relevant and actionable.
	- Query 3 (password reset): both methods provided clear step-by-step guidance.
	- Query 11 (save for later): both methods produced concise, practical answers.

5. **Common weakness across both methods**.
	- Hallucination risk: responses sometimes implied specific platform workflows/policies without guaranteed backend truth.
	- Escalation tendency: some replies ask follow-up questions rather than resolving directly.

## 4) Conclusion and Limitations

### Conclusion

`llama3.2:3b` running locally through Ollama is suitable for a baseline offline customer support assistant for routine e-commerce queries. It provides coherent language quality and generally relevant guidance, with acceptable usefulness for first-line support.

In this experiment, zero-shot prompting slightly outperformed one-shot prompting on practical utility, even though both were similarly coherent.

### Limitations

1. **No real-time business context**
	- The model cannot actually access live order data, payment systems, account settings, or internal policy engines.

2. **Hallucination/assumption risk**
	- The model may invent workflow details or policy specifics when uncertain.

3. **Single-run, manual scoring bias**
	- Scores are human-assigned and can vary by evaluator.

4. **Small model constraints**
	- `3B` is efficient but less robust for nuanced edge cases than larger models.

### Recommended Next Steps

- Add retrieval-augmented generation (RAG) over approved policy documents.
- Add strict response templates for high-risk intents (refunds, payment failures, cancellations).
- Add guardrails to prevent policy invention and force escalation when uncertain.
- Compare with a second local model (for example, Mistral or Phi) under the same rubric.