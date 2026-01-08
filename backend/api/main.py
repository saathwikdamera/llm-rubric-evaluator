#type:ignore
from fastapi import FastAPI
from pydantic import BaseModel
from backend.judge.evaluator import evaluate_answer
from backend.judge.pairwise_evaluator import evaluate_pairwise
from experiments.aggregate_evaluation import run_aggregate_evaluation

app = FastAPI(title="LLM Rubric Evaluator")


# ----------- Request Models -----------

class SingleEvalRequest(BaseModel):
    question: str
    answer: str


class PairwiseEvalRequest(BaseModel):
    question: str
    answer_a: str
    answer_b: str


# ----------- Routes -----------

@app.post("/evaluate")
def single_evaluation(req: SingleEvalRequest):
    return evaluate_answer(req.question, req.answer)


@app.post("/compare")
def pairwise_evaluation(req: PairwiseEvalRequest):
    return evaluate_pairwise(
        req.question, req.answer_a, req.answer_b
    )


@app.get("/aggregate")
def aggregate_evaluation():
    _, score = run_aggregate_evaluation()
    return score
