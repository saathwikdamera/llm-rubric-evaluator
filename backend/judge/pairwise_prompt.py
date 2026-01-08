PAIRWISE_JUDGE_PROMPT = """
You are an impartial academic evaluator.

Your task is to compare two responses to the same question using the rubric below.
Judge only the content of the responses.

Rubric Criteria:
1. Reasoning
2. Clarity
3. Helpfulness
4. Accuracy

Question:
{question}

Response A:
{answer_a}

Response B:
{answer_b}

For EACH criterion:
- Decide which response is better (A or B)
- Provide a brief justification

Return STRICT JSON in the following format ONLY:

{{
  "reasoning_better": "A" or "B",
  "reasoning_justification": "<why this response has better reasoning>",

  "clarity_better": "A" or "B",
  "clarity_justification": "<why this response is clearer>",

  "helpfulness_better": "A" or "B",
  "helpfulness_justification": "<why this response is more helpful>",

  "accuracy_better": "A" or "B",
  "accuracy_justification": "<why this response is more accurate>",

  "final_justification": "<overall summary of why the winning response is better>"
}}

Do NOT include anything outside this JSON.
"""
