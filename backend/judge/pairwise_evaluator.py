# type: ignore
import json
import re

from backend.judge.pairwise_prompt import PAIRWISE_JUDGE_PROMPT
from backend.services.llm_service import call_llm


def extract_json(text: str) -> dict:
    """
    Extract the first JSON object from LLM output
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON object found in LLM output")
    return json.loads(match.group())


def evaluate_pairwise(question: str, answer_a: str, answer_b: str) -> dict:
    """
    Pairwise evaluation using rubric-based judging with
    criterion-wise justifications and majority voting.
    """

    # 1️⃣ Build prompt
    prompt = PAIRWISE_JUDGE_PROMPT.format(
        question=question,
        answer_a=answer_a,
        answer_b=answer_b
    )

    # 2️⃣ Call LLM
    raw_output = call_llm(prompt)

    # 3️⃣ Parse JSON
    evaluation = extract_json(raw_output)

    # 4️⃣ Majority voting using rubric criteria
    votes = [
        evaluation["reasoning_better"],
        evaluation["clarity_better"],
        evaluation["helpfulness_better"],
        evaluation["accuracy_better"],
    ]

    # Determine final winner logically
    final_winner = max(set(votes), key=votes.count)
    evaluation["final_winner"] = final_winner

    return evaluation


