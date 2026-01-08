#type:ignore
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from experiments.aggregate_evaluation import run_aggregate_evaluation

st.set_page_config(page_title="Evaluation Dashboard", layout="wide")

st.title("📊 Evaluation Dashboard")

results, score = run_aggregate_evaluation()

# ---------------- OVERALL SCORE ----------------
st.subheader("Overall Performance")

col1, col2 = st.columns(2)
col1.metric("Answer A Wins", score["A"])
col2.metric("Answer B Wins", score["B"])

# ---------------- BAR CHART ----------------
st.subheader("Win Distribution")

fig, ax = plt.subplots()
ax.bar(score.keys(), score.values())
ax.set_xlabel("Answer / Model")
ax.set_ylabel("Wins")
st.pyplot(fig)

# ---------------- TABLE ----------------
st.subheader("Per-Question Results")

table_data = [
    {"Question": r["question"], "Winner": r["winner"]}
    for r in results
]

df = pd.DataFrame(table_data)
st.dataframe(df)

# ---------------- INTERPRETATION ----------------
st.subheader("Summary")

winner = "A" if score["A"] > score["B"] else "B"
st.success(f"Overall better performing answer: **Answer {winner}**")
