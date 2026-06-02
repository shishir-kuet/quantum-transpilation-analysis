import pandas as pd
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

from circuits.ghz import create_ghz_circuit
from experiments.common import transpile_circuit
from utils.csv_export import save_csv
from utils.metrics import calculate_fidelity
from utils.plotting import plot_fidelity_heatmap
from utils.reporting import refresh_default_report
from utils.topology import build_coupling_maps


def _build_noise_model(single_qubit_error: float, two_qubit_error: float) -> NoiseModel:
    noise_model = NoiseModel()
    error1 = depolarizing_error(single_qubit_error, 1)
    error2 = depolarizing_error(two_qubit_error, 2)

    noise_model.add_all_qubit_quantum_error(error1, ["rz", "sx"])
    noise_model.add_all_qubit_quantum_error(error2, ["cx"])

    return noise_model


def run_experiment(
    num_qubits: int = 5,
    output_dir: str = "results",
    shots: int = 1000,
) -> list[dict]:
    circuit = create_ghz_circuit(num_qubits, measure=True)
    correct_outcomes = ["0" * num_qubits, "1" * num_qubits]
    optimization_levels = [0, 1, 2, 3]
    noise_strengths = [0.0, 0.02, 0.05]
    rows: list[dict] = []

    for backend_name, coupling_map in build_coupling_maps(num_qubits).items():
        for layout_strategy in ["default", "hardware_aware"]:
            for level in optimization_levels:
                transpiled = transpile_circuit(
                    circuit,
                    optimization_level=level,
                    coupling_map=coupling_map,
                    layout_strategy=layout_strategy,
                )

                for strength in noise_strengths:
                    noise_model = _build_noise_model(strength, min(2 * strength, 1.0))
                    simulator = AerSimulator(noise_model=noise_model)
                    result = simulator.run(transpiled, shots=shots).result()
                    counts = result.get_counts()

                    rows.append(
                        {
                            "backend": backend_name,
                            "layout_strategy": layout_strategy,
                            "optimization_level": level,
                            "noise_strength": strength,
                            "two_qubit_strength": min(2 * strength, 1.0),
                            "fidelity": calculate_fidelity(counts, correct_outcomes),
                        }
                    )

    save_csv(rows, f"{output_dir}/raw_data/exp4_fidelity_analysis.csv")

    dataframe = pd.DataFrame(rows)
    pivot = dataframe.pivot_table(
        index=["backend", "layout_strategy", "optimization_level"],
        columns="noise_strength",
        values="fidelity",
    )
    pivot.to_csv(f"{output_dir}/tables/exp4_fidelity_pivot.csv")

    plot_fidelity_heatmap(rows, f"{output_dir}/plots/exp4_fidelity_heatmap.png")
    refresh_default_report(output_dir)

    return rows
