#!/usr/bin/env python3
"""
compare_tools_visualization.py

Reads overall metric CSVs for multiple tools and generates:
  1. Vertical bar chart (Precision, Recall, F1) per tool with 95% CI.
  2. Scatter plot (Precision vs Recall) showing quadrants and meaning.

Exports both charts as PDF files.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# === CONFIGURATION ===

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Tool names and file paths
TOOLS = ["Aromalia", "xNose", "TSDETECT", "PyTest-Smell"]

TOOL_FILES = [
    os.path.join(CURRENT_DIR, "..", "results", "aromalia-global-overall-metrics.csv"),
    os.path.join(CURRENT_DIR, "..", "results", "xnose-overall-metrics.csv"),
    os.path.join(CURRENT_DIR, "..", "results", "tsdetect-overall-metrics.csv"),
    os.path.join(CURRENT_DIR, "..", "results", "pytest-smell-overall-metrics.csv"),
]

# Output chart paths
OUTPUT_BAR_CHART = os.path.join(CURRENT_DIR, "..", "results", "fig-rq1-tools-comparison-bar.pdf")
OUTPUT_SCATTER_CHART = os.path.join(CURRENT_DIR, "..", "results", "fig-rq1-tools-precision-recall-scatter.pdf")

# Matplotlib styling
sns.set_theme(style="whitegrid", font_scale=1.1)


# === FUNCTIONS ===

def load_metrics():
    """Load overall metric files for all tools and merge into a single DataFrame."""
    data = []
    for tool, file_path in zip(TOOLS, TOOL_FILES):
        if not os.path.exists(file_path):
            print(f"⚠️ Skipping {tool}: file not found → {file_path}")
            continue
        df = pd.read_csv(file_path)
        df["Tool"] = tool
        data.append(df)
    combined = pd.concat(data, ignore_index=True)
    return combined


def plot_bar_chart(df, output_path):
    """Create bar chart showing metrics (Precision, Recall, F1) with 95% CI per tool."""
    melted = df.melt(
        id_vars=["Tool"],
        value_vars=["Precision", "Recall", "F1"],
        var_name="Metric",
        value_name="Value"
    )

    # Confidence intervals (lower/upper)
    ci_lower = {
        "Precision": "Precision_CI_Lower",
        "Recall": "Recall_CI_Lower",
        "F1": "F1_CI_Lower"
    }
    ci_upper = {
        "Precision": "Precision_CI_Upper",
        "Recall": "Recall_CI_Upper",
        "F1": "F1_CI_Upper"
    }

    plt.figure(figsize=(8, 6))
    palette = sns.color_palette("Set2", n_colors=len(TOOLS))

    # Draw bars with error bars
    for i, metric in enumerate(["Precision", "Recall", "F1"]):
        subset = df[["Tool", metric, ci_lower[metric], ci_upper[metric]]]
        plt.bar(
            [t + (i - 1) * 0.25 for t in range(len(subset["Tool"]))],
            subset[metric],
            width=0.25,
            color=palette[i],
            label=metric,
            yerr=[
                subset[metric] - subset[ci_lower[metric]],
                subset[ci_upper[metric]] - subset[metric],
            ],
            capsize=5,
        )

    plt.xticks(range(len(df["Tool"])), df["Tool"])
    plt.ylabel("Score")
    plt.ylim(0, 1.05)
    # plt.title("Precision, Recall, and F1 for Each Tool (95% CI)")
    plt.legend(title="Metric")
    plt.tight_layout()
    plt.savefig(output_path, format="pdf")
    plt.close()
    print(f"✅ Bar chart saved to: {output_path}")


def plot_scatter_chart(df, output_path):
    """Create scatter plot of Recall vs Precision with quadrants and labels."""
    plt.figure(figsize=(7, 7))

    # Extract points
    for i, row in df.iterrows():
        plt.scatter(
            row["Recall"], row["Precision"],
            label=row["Tool"],
            s=100, edgecolor='black'
        )
        plt.text(row["Recall"] + 0.005, row["Precision"] + 0.005, row["Tool"], fontsize=10)

    # Quadrant lines
    mid_recall = df["Recall"].mean()
    mid_precision = df["Precision"].mean()

    plt.axvline(mid_recall, color="gray", linestyle="--", linewidth=1)
    plt.axhline(mid_precision, color="gray", linestyle="--", linewidth=1)

    # Add explanations for quadrant lines
    plt.text(mid_recall - 0.03, -0.08, "Mean Recall", fontsize=8, color="black", rotation=90)
    plt.text(-0.08, mid_precision + 0.01, "Mean Precision", fontsize=8, color="black")

    # Quadrant labels
    plt.text(mid_recall + 0.02, mid_precision + 0.03, "High Recall / High Precision", fontsize=9, color="green")
    plt.text(mid_recall - 0.38, mid_precision + 0.03, "High Precision / Low Recall", fontsize=9, color="blue")
    plt.text(mid_recall + 0.02, mid_precision - 0.07, "High Recall / Low Precision", fontsize=9, color="orange")
    plt.text(mid_recall - 0.38, mid_precision - 0.07, "Low Recall / Low Precision", fontsize=9, color="red")

    plt.xlabel("Recall")
    plt.ylabel("Precision")
    # plt.title("Precision vs Recall Across Tools")
    plt.xlim(-0.1, 1.1)
    plt.ylim(-0.1, 1.1)
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.savefig(output_path, format="pdf")
    plt.close()
    print(f"✅ Scatter plot saved to: {output_path}")


# === MAIN ===

def main():
    df = load_metrics()
    if df.empty:
        print("❌ No data found. Please check input file paths.")
        return

    plot_bar_chart(df, OUTPUT_BAR_CHART)
    plot_scatter_chart(df, OUTPUT_SCATTER_CHART)


if __name__ == "__main__":
    main()
