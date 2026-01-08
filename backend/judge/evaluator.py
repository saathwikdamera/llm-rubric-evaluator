import json
import re
from backend.judge.prompt_template import RUBRIC_JUDGE_PROMPT
from backend.services.llm_service import call_llm

def extract_json(text: str) -> dict:
    """
    Extracts the first JSON object found in text
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON object found in LLM output")
    return json.loads(match.group())

def evaluate_answer(question: str, answer: str) -> dict:
    prompt = RUBRIC_JUDGE_PROMPT.format(
        question=question,
        answer=answer
    )

    raw_output = call_llm(prompt)

    try:
        evaluation = extract_json(raw_output)
    except Exception:
        raise ValueError("LLM returned invalid JSON")

    return evaluation

