import pandas as pd
from qiskit import transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit.transpiler import CouplingMap

from circuits.ghz import create_ghz_circuit
from utils.csv_export import save_csv
from utils.metrics import calculate_fidelity

BASIS_GATES = ["rz", "sx", "cx"]


def _build_coupling_maps() -> dict:
    linear = CouplingMap([(0, 1), (1, 2), (2, 3), (3, 4)])
    ring = CouplingMap([(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
    star = CouplingMap([(0, 1), (0, 2), (0, 3), (0, 4)])

    return {
        "linear": linear,
        "ring": ring,
        "star": star,
    }


def _build_noise_model(single_qubit_error: float, two_qubit_error: float) -> NoiseModel:
    noise_model = NoiseModel()
    error1 = depolarizing_error(single_qubit_error, 1)
    error2 = depolarizing_error(two_qubit_error, 2)

    noise_model.add_all_qubit_quantum_error(error1, ["rz", "sx"])
    noise_model.add_all_qubit_quantum_error(error2, ["cx"])

    return noise_model


def _run_counts(circuit, simulator, shots: int) -> dict:
    transpiled = transpile(circuit, simulator, basis_gates=BASIS_GATES)
    result = simulator.run(transpiled, shots=shots).result()
    return result.get_counts()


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

    for backend_name, coupling_map in _build_coupling_maps().items():
        for level in optimization_levels:
            transpiled = transpile(
                circuit,
                basis_gates=BASIS_GATES,
                coupling_map=coupling_map,
                optimization_level=level,
            )

            for strength in noise_strengths:
                noise_model = _build_noise_model(strength, min(2 * strength, 1.0))
                simulator = AerSimulator(noise_model=noise_model)
                result = simulator.run(transpiled, shots=shots).result()
                counts = result.get_counts()

                rows.append(
                    {
                        "backend": backend_name,
                        "optimization_level": level,
                        "noise_strength": strength,
                        "two_qubit_strength": min(2 * strength, 1.0),
                        "fidelity": calculate_fidelity(counts, correct_outcomes),
                    }
                )

    save_csv(rows, f"{output_dir}/raw_data/exp4_fidelity_analysis.csv")

    dataframe = pd.DataFrame(rows)
    pivot = dataframe.pivot_table(
        index=["backend", "optimization_level"],
        columns="noise_strength",
        values="fidelity",
    )
    pivot.to_csv(f"{output_dir}/tables/exp4_fidelity_pivot.csv")

    return rows
