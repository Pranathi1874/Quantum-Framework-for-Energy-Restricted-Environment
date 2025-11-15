import matplotlib.pyplot as plt
import pandas as pd

def plot_performance(log_path):
    df = pd.read_csv(log_path)
    fig, ax = plt.subplots()
    for algo in df["Algorithm"].unique():
        subset = df[df["Algorithm"] == algo]
        ax.bar(subset["Scenario"], subset["Time(s)"], label=algo)
    ax.set_xlabel("Scenario")
    ax.set_ylabel("Time (s)")
    ax.set_title("AES vs AES+QKD Computation Time")
    ax.legend()
    plt.show()
