#type:ignore
import sys
import os


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from backend.judge.evaluator import evaluate_answer
from backend.judge.pairwise_evaluator import evaluate_pairwise
from experiments.aggregate_evaluation import run_aggregate_evaluation
if "history" not in st.session_state:
    st.session_state.history = []
st.set_page_config(page_title="LLM Rubric Evaluator", layout="wide")

st.title("LLM Rubric-Based Evaluator")

# -------- TABS --------
tab1, tab2, tab3 = st.tabs([
    "Single Answer Evaluation",
    "Pairwise Comparison",
    "Dashboard"
])

# =====================================================
# TAB 1: SINGLE ANSWER EVALUATION
# =====================================================
with tab1:
    st.header("Single Answer Evaluation")

    question = st.text_area("Enter Question", key="single_q")
    answer = st.text_area("Enter Answer", key="single_a")

    if st.button("Evaluate Answer"):
        if question and answer:
            with st.spinner("Evaluating..."):
                result = evaluate_answer(question, answer)

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Reasoning", result["reasoning_score"])
            col2.metric("Clarity", result["clarity_score"])
            col3.metric("Helpfulness", result["helpfulness_score"])
            col4.metric("Accuracy", result["accuracy_score"])

            st.subheader("Detailed Feedback")
            st.json(result)
        else:
            st.warning("Please enter both question and answer.")

# =====================================================
# TAB 2: PAIRWISE COMPARISON
# =====================================================
with tab2:
    st.header("Pairwise Answer Comparison")

    question = st.text_area("Enter Question", key="pair_q")
    answer_a = st.text_area("Enter Answer A", key="pair_a")
    answer_b = st.text_area("Enter Answer B", key="pair_b")

    if st.button("Compare Answers"):
        if question and answer_a and answer_b:
            with st.spinner("Comparing..."):
                result = evaluate_pairwise(question, answer_a, answer_b)

# Store result in session history
                st.session_state.history.append({
                "question": question,
                "winner": result["final_winner"]
                })

                st.success(f"🏆 Winner: Answer {result['final_winner']}")
                st.json(result)

        else:
            st.warning("Please fill in all fields.")

# =====================================================
# TAB 3: DASHBOARD
# =====================================================
with tab3:
    st.header("📊 Live Evaluation Dashboard")

    # ---- RESET BUTTON ----
    col_reset, col_info = st.columns([1, 4])

    with col_reset:
        if st.button("🔄 Reset Dashboard"):
            st.session_state.history = []
            st.success("Dashboard reset successfully!")

    with col_info:
        st.caption("Clears all previous pairwise evaluation results.")

    # ---- DASHBOARD CONTENT ----
    if len(st.session_state.history) == 0:
        st.info("No evaluations yet. Run some pairwise comparisons first.")
    else:
        # Count wins
        score = {"A": 0, "B": 0}
        for item in st.session_state.history:
            score[item["winner"]] += 1

        # ---- METRICS ----
        col1, col2 = st.columns(2)
        col1.metric("Answer A Wins", score["A"])
        col2.metric("Answer B Wins", score["B"])

        # ---- BAR CHART ----
        st.subheader("Win Distribution")
        fig, ax = plt.subplots()
        ax.bar(score.keys(), score.values())
        ax.set_xlabel("Answer")
        ax.set_ylabel("Wins")
        st.pyplot(fig)

        # ---- TABLE ----
        st.subheader("Per-Question Results")
        st.table(st.session_state.history)

        # ---- SUMMARY ----
        if score["A"] > score["B"]:
            st.success("🏆 Overall better performing answer: A")
        elif score["B"] > score["A"]:
            st.success("🏆 Overall better performing answer: B")
        else:
            st.warning("⚖️ Both answers are equally strong.")


