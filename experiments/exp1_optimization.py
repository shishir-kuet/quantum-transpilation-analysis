from qiskit import transpile

from circuits.random_circuit import create_random_circuit
from utils.csv_export import save_csv
from utils.metrics import calculate_depth, calculate_gate_count
from utils.plotting import plot_optimization_vs_depth, plot_optimization_vs_gate_count

BASIS_GATES = ["rz", "sx", "cx"]


def run_experiment(
    num_qubits: int = 5,
    depth: int = 12,
    seed: int = 42,
    output_dir: str = "results",
) -> list[dict]:
    circuit = create_random_circuit(num_qubits, depth, seed=seed)
    rows: list[dict] = []
    diagrams: list[tuple[int, str]] = []

    for level in [0, 1, 2, 3]:
        transpiled = transpile(
            circuit,
            basis_gates=BASIS_GATES,
            optimization_level=level,
        )

        rows.append(
            {
                "optimization_level": level,
                "depth": calculate_depth(transpiled),
                "gate_count": calculate_gate_count(transpiled),
            }
        )
        diagrams.append((level, str(transpiled.draw("text"))))

    save_csv(rows, f"{output_dir}/raw_data/exp1_optimization.csv")
    plot_optimization_vs_depth(rows, f"{output_dir}/plots/exp1_optimization_depth.png")
    plot_optimization_vs_gate_count(
        rows, f"{output_dir}/plots/exp1_optimization_gate_count.png"
    )

    diagram_path = f"{output_dir}/tables/exp1_circuit_diagrams.txt"
    with open(diagram_path, "w", encoding="utf-8") as handle:
        for level, diagram in diagrams:
            handle.write(f"Optimization Level {level}\n")
            handle.write(diagram)
            handle.write("\n\n")

    return rows
