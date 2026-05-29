import os
import matplotlib.pyplot as plt


def _ensure_dir(file_path: str) -> None:
    os.makedirs(os.path.dirname(file_path), exist_ok=True)


def plot_optimization_vs_depth(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    levels = [row["optimization_level"] for row in rows]
    depths = [row["depth"] for row in rows]

    plt.figure(figsize=(6, 4))
    plt.plot(levels, depths, marker="o")
    plt.xlabel("Optimization Level")
    plt.ylabel("Depth")
    plt.title("Optimization vs Depth")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_optimization_vs_gate_count(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    levels = [row["optimization_level"] for row in rows]
    gates = [row["gate_count"] for row in rows]

    plt.figure(figsize=(6, 4))
    plt.plot(levels, gates, marker="o", color="tab:orange")
    plt.xlabel("Optimization Level")
    plt.ylabel("Gate Count")
    plt.title("Optimization vs Gate Count")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_noise_vs_fidelity(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    noise = [row["noise_strength"] for row in rows]
    fidelity = [row["fidelity"] for row in rows]

    plt.figure(figsize=(6, 4))
    plt.plot(noise, fidelity, marker="o", color="tab:green")
    plt.xlabel("Noise Strength")
    plt.ylabel("Fidelity")
    plt.title("Noise vs Fidelity")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_backend_vs_swap(rows: list[dict], output_path: str) -> None:
    _ensure_dir(output_path)
    backends = [row["backend"] for row in rows]
    swaps = [row["swap_count"] for row in rows]

    plt.figure(figsize=(6, 4))
    plt.bar(backends, swaps, color="tab:purple")
    plt.xlabel("Backend")
    plt.ylabel("SWAP Count")
    plt.title("Backend vs SWAP Count")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
