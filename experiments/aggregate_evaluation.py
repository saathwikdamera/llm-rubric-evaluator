import json
from backend.judge.pairwise_evaluator import evaluate_pairwise

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)

def run_aggregate_evaluation():
    questions = load_json("data/questions.json")
    answers_a = load_json("data/answers_A.json")
    answers_b = load_json("data/answers_B.json")

    results = []
    score = {"A": 0, "B": 0}

    for q in questions:
        result = evaluate_pairwise(q, answers_a[q], answers_b[q])
        results.append({
            "question": q,
            "winner": result["winner"],
            "details": result
        })
        score[result["winner"]] += 1

    return results, score


if __name__ == "__main__":
    results, score = run_aggregate_evaluation()
    print("Final Score:", score)
