from __future__ import annotations

import os
from datetime import date

import pandas as pd


def _safe_read_csv(path: str) -> pd.DataFrame | None:
    if not os.path.exists(path):
        return None
    return pd.read_csv(path)


def _format_cell(value: object) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and value != value:
        return ""
    if isinstance(value, float):
        return f"{value:.4f}".rstrip("0").rstrip(".")
    return str(value)


def _dataframe_to_markdown(dataframe: pd.DataFrame) -> str:
    columns = list(dataframe.columns)
    header = "| " + " | ".join(str(column) for column in columns) + " |"
    separator = "| " + " | ".join("---" for _ in columns) + " |"
    rows = []

    for _, series in dataframe.iterrows():
        row = "| " + " | ".join(_format_cell(series[column]) for column in columns) + " |"
        rows.append(row)

    return "\n".join([header, separator, *rows])


def generate_markdown_report(
    optimization_csv: str,
    topology_csv: str,
    noise_csv: str,
    fidelity_csv: str,
    output_path: str,
    plots_dir: str,
) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    opt_df = _safe_read_csv(optimization_csv)
    topo_df = _safe_read_csv(topology_csv)
    noise_df = _safe_read_csv(noise_csv)
    fidelity_df = _safe_read_csv(fidelity_csv)

    lines: list[str] = []
    lines.append("# Hardware-Aware Quantum Circuit Benchmarking Report")
    lines.append("")
    lines.append(f"Date: {date.today().isoformat()}")
    lines.append("")
    lines.append("## Overview")
    lines.append(
        "This report summarizes automated benchmarks for transpilation, routing, noise "
        "sensitivity, and fidelity across multiple circuit families and hardware topologies."
    )
    lines.append("")
    lines.append("## Generated Artifacts")
    lines.append(f"- Optimization CSV: {optimization_csv}")
    lines.append(f"- Topology CSV: {topology_csv}")
    lines.append(f"- Noise CSV: {noise_csv}")
    lines.append(f"- Fidelity CSV: {fidelity_csv}")
    lines.append("")

    if opt_df is not None and not opt_df.empty:
        lines.append("## Optimization vs Custom Pass")
        summary = (
            opt_df.groupby(["pipeline", "optimization_level"])[
                ["depth", "gate_count", "cx_count", "swap_count"]
            ]
            .mean()
            .reset_index()
        )
        lines.append("Average metrics by optimization level and pipeline:")
        lines.append("")
        lines.append(_dataframe_to_markdown(summary.reset_index(drop=True)))
        lines.append("")
        lines.append("Plots:")
        lines.append(f"- {os.path.join(plots_dir, 'exp1_optimization_depth.png')}")
        lines.append(f"- {os.path.join(plots_dir, 'exp1_optimization_gate_count.png')}")
        lines.append("")

    if topo_df is not None and not topo_df.empty:
        lines.append("## Topology and Layout Effects")
        summary = (
            topo_df.groupby(["backend", "layout_strategy"])[
                ["depth", "swap_count", "cx_count"]
            ]
            .mean()
            .reset_index()
        )
        lines.append("Average routing overhead by topology and layout strategy:")
        lines.append("")
        lines.append(_dataframe_to_markdown(summary.reset_index(drop=True)))
        lines.append("")
        lines.append("Plots:")
        lines.append(f"- {os.path.join(plots_dir, 'exp2_backend_swap_count.png')}")
        lines.append(f"- {os.path.join(plots_dir, 'exp2_backend_depth.png')}")
        lines.append("")

    if noise_df is not None and not noise_df.empty:
        lines.append("## Noise Sensitivity")
        summary = noise_df.groupby(["noise_strength"])[["fidelity"]].mean().reset_index()
        lines.append("Average fidelity vs noise strength:")
        lines.append("")
        lines.append(_dataframe_to_markdown(summary.reset_index(drop=True)))
        lines.append("")
        lines.append("Plots:")
        lines.append(f"- {os.path.join(plots_dir, 'exp3_noise_fidelity.png')}")
        lines.append("")

    if fidelity_df is not None and not fidelity_df.empty:
        lines.append("## Combined Fidelity Analysis")
        summary = (
            fidelity_df.groupby(
                ["backend", "layout_strategy", "optimization_level"]
            )[["fidelity"]]
            .mean()
            .reset_index()
        )
        lines.append("Fidelity averaged by topology, layout strategy, and optimization level:")
        lines.append("")
        lines.append(_dataframe_to_markdown(summary.reset_index(drop=True)))
        lines.append("")
        lines.append("Plots:")
        lines.append(f"- {os.path.join(plots_dir, 'exp4_fidelity_heatmap.png')}")
        lines.append("")

    lines.append("## Conclusions")
    lines.append(
        "Poor layouts increase routing overhead, leading to higher SWAP counts and longer "
        "depth. Higher depth amplifies noise sensitivity, reducing fidelity. Hardware-aware "
        "mapping and targeted optimization reduce CX and SWAP usage, improving overall circuit "
        "quality under realistic noise models."
    )

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))


def refresh_default_report(results_root: str = "results") -> None:
    generate_markdown_report(
        os.path.join(results_root, "raw_data", "exp1_optimization.csv"),
        os.path.join(results_root, "raw_data", "exp2_backend_compare.csv"),
        os.path.join(results_root, "raw_data", "exp3_noise_analysis.csv"),
        os.path.join(results_root, "raw_data", "exp4_fidelity_analysis.csv"),
        os.path.join(results_root, "reports", "benchmark_report.md"),
        os.path.join(results_root, "plots"),
    )
