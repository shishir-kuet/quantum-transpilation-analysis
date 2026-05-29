from qiskit import transpile
from qiskit.transpiler import CouplingMap

from circuits.random_circuit import create_random_circuit
from utils.csv_export import save_csv
from utils.metrics import (
    calculate_cx_count,
    calculate_depth,
    calculate_gate_count,
    calculate_swap_count,
)
from utils.plotting import plot_backend_vs_swap

BASIS_GATES = ["rz", "sx", "cx", "swap"]


def _build_coupling_maps() -> dict:
    linear = CouplingMap([(0, 1), (1, 2), (2, 3), (3, 4)])
    ring = CouplingMap([(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
    star = CouplingMap([(0, 1), (0, 2), (0, 3), (0, 4)])

    return {
        "linear": linear,
        "ring": ring,
        "star": star,
    }


def run_experiment(
    num_qubits: int = 5,
    depth: int = 16,
    seed: int = 7,
    output_dir: str = "results",
) -> list[dict]:
    circuit = create_random_circuit(num_qubits, depth, seed=seed)
    rows: list[dict] = []

    initial_layout = list(range(num_qubits))

    for name, coupling_map in _build_coupling_maps().items():
        transpiled = transpile(
            circuit,
            basis_gates=BASIS_GATES,
            coupling_map=coupling_map,
            initial_layout=initial_layout,
            layout_method="trivial",
            routing_method="basic",
            seed_transpiler=seed,
            optimization_level=1,
        )

        rows.append(
            {
                "backend": name,
                "depth": calculate_depth(transpiled),
                "gate_count": calculate_gate_count(transpiled),
                "swap_count": calculate_swap_count(transpiled),
                "cx_count": calculate_cx_count(transpiled),
            }
        )

    save_csv(rows, f"{output_dir}/raw_data/exp2_backend_compare.csv")
    plot_backend_vs_swap(rows, f"{output_dir}/plots/exp2_backend_swap_count.png")

    return rows
