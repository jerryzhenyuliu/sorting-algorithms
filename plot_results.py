"""Plot the timing CSV. One chart per distribution, each chart shows all algorithms."""

import os

import matplotlib.pyplot as plt
import pandas as pd

COLORS = {
    "bubble":       "#E74C3C",
    "insertion":    "#E67E22",
    "merge":        "#27AE60",
    "quick_random": "#2980B9",
    "quick_3way":   "#8E44AD",
    "counting":     "#16A085",
}

CSV = os.path.join(os.path.dirname(__file__), "results", "times.csv")
OUT_DIR = os.path.join(os.path.dirname(__file__), "results")


def plot_by_distribution(df):
    dists = sorted(df["distribution"].unique())
    fig, axes = plt.subplots(2, 3, figsize=(15, 9))
    fig.suptitle("Sort time vs n, by input distribution", fontsize=13)
    for ax, dist in zip(axes.flat, dists):
        sub = df[df["distribution"] == dist]
        for algo in sub["algorithm"].unique():
            rows = sub[sub["algorithm"] == algo].sort_values("n")
            ax.plot(rows["n"], rows["time_ms"],
                    marker="o", markersize=4, linewidth=1.5,
                    color=COLORS.get(algo, "gray"), label=algo)
        ax.set_title(dist)
        ax.set_xlabel("n")
        ax.set_ylabel("time (ms)")
        ax.legend(fontsize=7)
        ax.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    out = os.path.join(OUT_DIR, "time_by_distribution.png")
    plt.savefig(out, dpi=140, bbox_inches="tight")
    print(f"saved {out}")
    plt.close()


def plot_loglog_random(df):
    sub = df[df["distribution"] == "random"]
    fig, ax = plt.subplots(figsize=(8, 6))
    for algo in sorted(sub["algorithm"].unique()):
        rows = sub[sub["algorithm"] == algo].sort_values("n")
        ax.plot(rows["n"], rows["time_ms"], marker="o",
                linewidth=2, color=COLORS.get(algo, "gray"), label=algo)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("n (log)"); ax.set_ylabel("time ms (log)")
    ax.set_title("Log-log on random input: slope ~2 means O(n^2), slope ~1 means O(n log n)")
    ax.legend()
    ax.grid(True, which="both", linestyle="--", alpha=0.4)
    plt.tight_layout()
    out = os.path.join(OUT_DIR, "loglog_random.png")
    plt.savefig(out, dpi=140, bbox_inches="tight")
    print(f"saved {out}")
    plt.close()


if __name__ == "__main__":
    df = pd.read_csv(CSV)
    plot_by_distribution(df)
    plot_loglog_random(df)
