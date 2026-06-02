from circuits.bell import create_bell_circuit
from circuits.ghz import create_ghz_circuit
from circuits.random_circuit import create_random_circuit
from experiments.common import apply_custom_optimizer, transpile_circuit
from utils.csv_export import save_csv
from utils.metrics import collect_metrics
from utils.plotting import plot_optimization_vs_depth, plot_optimization_vs_gate_count
from utils.reporting import refresh_default_report


def _generate_circuits(
    num_qubits: int, depth: int, num_random: int, seed: int
) -> list[tuple[str, str, object]]:
    circuits: list[tuple[str, str, object]] = []

    circuits.append(("bell", "bell_2q", create_bell_circuit()))
    circuits.append(("ghz", f"ghz_{num_qubits}q", create_ghz_circuit(num_qubits)))

    for index in range(num_random):
        circuit = create_random_circuit(num_qubits, depth, seed=seed + index)
        circuits.append(("random", f"random_{index}", circuit))

    return circuits


def run_experiment(
    num_qubits: int = 5,
    depth: int = 12,
    num_random: int = 6,
    seed: int = 42,
    output_dir: str = "results",
) -> list[dict]:
    rows: list[dict] = []
    circuits = _generate_circuits(num_qubits, depth, num_random, seed)

    for circuit_type, circuit_id, circuit in circuits:
        for level in [0, 1, 2, 3]:
            transpiled = transpile_circuit(circuit, optimization_level=level, seed=seed)
            base_metrics = collect_metrics(transpiled)

            rows.append(
                {
                    "circuit_type": circuit_type,
                    "circuit_id": circuit_id,
                    "optimization_level": level,
                    "pipeline": "builtin",
                    **base_metrics,
                }
            )

            custom = apply_custom_optimizer(transpiled)
            custom_metrics = collect_metrics(custom)
            rows.append(
                {
                    "circuit_type": circuit_type,
                    "circuit_id": circuit_id,
                    "optimization_level": level,
                    "pipeline": "custom",
                    **custom_metrics,
                }
            )

    save_csv(rows, f"{output_dir}/raw_data/exp1_optimization.csv")
    plot_optimization_vs_depth(rows, f"{output_dir}/plots/exp1_optimization_depth.png")
    plot_optimization_vs_gate_count(
        rows, f"{output_dir}/plots/exp1_optimization_gate_count.png"
    )
    refresh_default_report(output_dir)

    return rows
