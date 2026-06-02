import os

import matplotlib.pyplot as plt
import pandas as pd


def _ensure_dir(file_path: str) -> None:
    os.makedirs(os.path.dirname(file_path), exist_ok=True)


def plot_optimization_vs_depth(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    dataframe = pd.DataFrame(rows)
    grouped = (
        dataframe.groupby(["pipeline", "optimization_level"], dropna=False)["depth"]
        .mean()
        .reset_index()
    )

    plt.figure(figsize=(6, 4))
    for pipeline in grouped["pipeline"].unique():
        subset = grouped[grouped["pipeline"] == pipeline]
        plt.plot(
            subset["optimization_level"],
            subset["depth"],
            marker="o",
            label=pipeline,
        )
    plt.xlabel("Optimization Level")
    plt.ylabel("Depth")
    plt.title("Optimization vs Depth")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_optimization_vs_gate_count(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    dataframe = pd.DataFrame(rows)
    grouped = (
        dataframe.groupby(["pipeline", "optimization_level"], dropna=False)[
            "gate_count"
        ]
        .mean()
        .reset_index()
    )

    plt.figure(figsize=(6, 4))
    for pipeline in grouped["pipeline"].unique():
        subset = grouped[grouped["pipeline"] == pipeline]
        plt.plot(
            subset["optimization_level"],
            subset["gate_count"],
            marker="o",
            label=pipeline,
        )
    plt.xlabel("Optimization Level")
    plt.ylabel("Gate Count")
    plt.title("Optimization vs Gate Count")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_noise_vs_fidelity(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    dataframe = pd.DataFrame(rows)
    grouped = (
        dataframe.groupby(["noise_strength"], dropna=False)["fidelity"]
        .mean()
        .reset_index()
    )

    plt.figure(figsize=(6, 4))
    plt.plot(
        grouped["noise_strength"],
        grouped["fidelity"],
        marker="o",
        color="tab:green",
    )
    plt.xlabel("Noise Strength")
    plt.ylabel("Fidelity")
    plt.title("Noise vs Fidelity")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_backend_vs_swap(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    dataframe = pd.DataFrame(rows)
    grouped = (
        dataframe.groupby(["backend", "layout_strategy"], dropna=False)["swap_count"]
        .mean()
        .reset_index()
    )

    backends = grouped["backend"].unique()
    layouts = grouped["layout_strategy"].unique()
    index = range(len(backends))
    width = 0.35

    plt.figure(figsize=(6, 4))
    for offset, layout in enumerate(layouts):
        subset = grouped[grouped["layout_strategy"] == layout]
        values = [
            float(subset[subset["backend"] == backend]["swap_count"].iloc[0])
            for backend in backends
        ]
        positions = [pos + (offset - len(layouts) / 2) * width + width / 2 for pos in index]
        plt.bar(positions, values, width=width, label=layout)

    plt.xticks(list(index), backends)
    plt.xlabel("Backend")
    plt.ylabel("SWAP Count")
    plt.title("Backend vs SWAP Count")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_backend_vs_depth(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    dataframe = pd.DataFrame(rows)
    grouped = (
        dataframe.groupby(["backend", "layout_strategy"], dropna=False)["depth"]
        .mean()
        .reset_index()
    )

    backends = grouped["backend"].unique()
    layouts = grouped["layout_strategy"].unique()
    index = range(len(backends))
    width = 0.35

    plt.figure(figsize=(6, 4))
    for offset, layout in enumerate(layouts):
        subset = grouped[grouped["layout_strategy"] == layout]
        values = [
            float(subset[subset["backend"] == backend]["depth"].iloc[0])
            for backend in backends
        ]
        positions = [pos + (offset - len(layouts) / 2) * width + width / 2 for pos in index]
        plt.bar(positions, values, width=width, label=layout)

    plt.xticks(list(index), backends)
    plt.xlabel("Backend")
    plt.ylabel("Depth")
    plt.title("Backend vs Depth")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_fidelity_heatmap(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    dataframe = pd.DataFrame(rows)
    pivot = dataframe.pivot_table(
        index="optimization_level",
        columns="noise_strength",
        values="fidelity",
        aggfunc="mean",
    )

    plt.figure(figsize=(6, 4))
    plt.imshow(pivot.values, aspect="auto", origin="lower", cmap="viridis")
    plt.colorbar(label="Fidelity")
    plt.xticks(range(len(pivot.columns)), [str(val) for val in pivot.columns])
    plt.yticks(range(len(pivot.index)), [str(val) for val in pivot.index])
    plt.xlabel("Noise Strength")
    plt.ylabel("Optimization Level")
    plt.title("Fidelity Heatmap")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
