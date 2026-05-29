from qiskit import transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

from circuits.ghz import create_ghz_circuit
from utils.csv_export import save_csv
from utils.metrics import calculate_fidelity
from utils.plotting import plot_noise_vs_fidelity

BASIS_GATES = ["rz", "sx", "cx"]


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
    noise_strengths = [0.0, 0.01, 0.03, 0.05, 0.1]
    rows: list[dict] = []

    for strength in noise_strengths:
        noise_model = _build_noise_model(strength, min(2 * strength, 1.0))
        simulator = AerSimulator(noise_model=noise_model)
        counts = _run_counts(circuit, simulator, shots)

        rows.append(
            {
                "noise_strength": strength,
                "two_qubit_strength": min(2 * strength, 1.0),
                "fidelity": calculate_fidelity(counts, correct_outcomes),
            }
        )

    save_csv(rows, f"{output_dir}/raw_data/exp3_noise_analysis.csv")
    plot_noise_vs_fidelity(rows, f"{output_dir}/plots/exp3_noise_fidelity.png")

    return rows
