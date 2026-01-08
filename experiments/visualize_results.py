#type:ignore
import matplotlib.pyplot as plt
from experiments.aggregate_evaluation import run_aggregate_evaluation

def plot_results(score):
    labels = score.keys()
    values = score.values()

    plt.bar(labels, values)
    plt.xlabel("Answer / Model")
    plt.ylabel("Number of Wins")
    plt.title("Pairwise Evaluation Results")

    plt.show()


if __name__ == "__main__":
    _, score = run_aggregate_evaluation()
    plot_results(score)
