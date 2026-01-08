# LLM-Based Answer Evaluation System

### An Explainable, Rubric-Based Framework for Evaluating Answer Quality Using Large Language Models

---

## Overview

Large Language Models (LLMs) can generate answers easily, but **evaluating the quality of those answers** remains a challenging problem.  
Most systems rely on a single correctness score or a single AI judgment, which can be **inconsistent, biased, or opaque**.

This project addresses that gap by building an **explainable, rubric-based answer evaluation system** that mimics how a **human examiner** evaluates responses — fairly, logically, and transparently.

---

## Problem Statement

Traditional AI-based systems focus on *answer generation*, not *answer evaluation*.  
Even when evaluation is performed, it is often:
- Based on a single score
- Lacking transparency
- Prone to inconsistent judgments

This project aims to design a **reliable and explainable evaluation framework** that:
- Assesses answer quality using multiple criteria
- Supports fair comparison between answers
- Provides clear justifications for decisions

---

## Key Features

- **Rubric-Based Evaluation** using multiple criteria
- **Pairwise Comparison** of two answers (A vs B)
- **Criterion-Wise Majority Voting** for reliable winner selection
- **Explainable AI Output** with per-criterion justifications
- **Live Interactive UI** built with Streamlit
- **Session-Based Dashboard** (no database required)
- **Model-Agnostic Design** (works with different LLMs)
- **Robust JSON Parsing & Error Handling**

---

## Evaluation Criteria

Each answer is evaluated using the following rubric:

- **Reasoning** – Logical explanation and depth of understanding  
- **Clarity** – Structure and ease of understanding  
- **Helpfulness** – Usefulness for a learner  
- **Accuracy** – Factual correctness  

Instead of relying on a single judgment, the system evaluates each criterion independently.

---

## Criterion-Wise Voting (Core Idea)

Rather than trusting a single AI decision, the system:

1. Evaluates which answer is better for each criterion
2. Treats each criterion as an independent “vote”
3. Determines the final winner using **majority voting**

This approach improves reliability and reduces inconsistencies in LLM judgments.

---

## 🔄 How the System Works

1. User inputs a question and one or two answers
2. The LLM evaluates answers using a predefined rubric
3. Each criterion produces a comparative judgment
4. Final winner is derived via criterion-wise majority voting
5. Results and explanations are displayed in the UI
6. A live dashboard aggregates evaluation outcomes

---

## 🏗️ System Architecture

- **UI Layer**: Streamlit-based web interface
- **Evaluation Layer**: Single-answer and pairwise evaluators
- **Prompt Layer**: Structured rubric-based prompts
- **LLM Layer**: External or local LLM (model-agnostic)
- **Aggregation Layer**: Session-based analytics (no database)

---

## 🛠️ Tech Stack

- Python
- Large Language Models (LLMs)
- Prompt Engineering
- Streamlit
- JSON-based structured evaluation

---

## 🚀 Installation & Setup

```bash
git clone <repository-url>
cd llm_rubric_evaluator
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run ui/app.py
