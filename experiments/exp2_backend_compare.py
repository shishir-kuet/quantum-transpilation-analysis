from circuits.random_circuit import create_random_circuit
from experiments.common import transpile_circuit
from utils.csv_export import save_csv
from utils.metrics import collect_metrics
from utils.plotting import plot_backend_vs_depth, plot_backend_vs_swap
from utils.reporting import refresh_default_report
from utils.topology import build_coupling_maps


def run_experiment(
    num_qubits: int = 5,
    depth: int = 16,
    num_random: int = 6,
    seed: int = 7,
    output_dir: str = "results",
) -> list[dict]:
    rows: list[dict] = []
    circuits = [
        (f"random_{index}", create_random_circuit(num_qubits, depth, seed=seed + index))
        for index in range(num_random)
    ]

    for backend_name, coupling_map in build_coupling_maps(num_qubits).items():
        for layout_strategy in ["default", "hardware_aware"]:
            for circuit_id, circuit in circuits:
                transpiled = transpile_circuit(
                    circuit,
                    optimization_level=1,
                    coupling_map=coupling_map,
                    layout_strategy=layout_strategy,
                    seed=seed,
                )
                rows.append(
                    {
                        "backend": backend_name,
                        "layout_strategy": layout_strategy,
                        "circuit_type": "random",
                        "circuit_id": circuit_id,
                        **collect_metrics(transpiled),
                    }
                )

    save_csv(rows, f"{output_dir}/raw_data/exp2_backend_compare.csv")
    plot_backend_vs_swap(rows, f"{output_dir}/plots/exp2_backend_swap_count.png")
    plot_backend_vs_depth(rows, f"{output_dir}/plots/exp2_backend_depth.png")
    refresh_default_report(output_dir)

    return rows
