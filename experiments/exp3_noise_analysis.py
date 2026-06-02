from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

from circuits.bell import create_bell_circuit
from circuits.ghz import create_ghz_circuit
from experiments.common import transpile_circuit
from utils.csv_export import save_csv
from utils.metrics import calculate_fidelity
from utils.plotting import plot_noise_vs_fidelity
from utils.reporting import refresh_default_report
from utils.topology import build_coupling_maps


def _build_noise_model(single_qubit_error: float, two_qubit_error: float) -> NoiseModel:
    noise_model = NoiseModel()
    error1 = depolarizing_error(single_qubit_error, 1)
    error2 = depolarizing_error(two_qubit_error, 2)

    noise_model.add_all_qubit_quantum_error(error1, ["rz", "sx"])
    noise_model.add_all_qubit_quantum_error(error2, ["cx"])

    return noise_model


def _run_counts(circuit, simulator, shots: int) -> dict:
    result = simulator.run(circuit, shots=shots).result()
    return result.get_counts()


def run_experiment(
    num_qubits: int = 5,
    output_dir: str = "results",
    shots: int = 1000,
) -> list[dict]:
    ghz = create_ghz_circuit(num_qubits, measure=True)
    bell = create_bell_circuit(measure=True)
    circuits = [
        ("ghz", ghz, ["0" * num_qubits, "1" * num_qubits]),
        ("bell", bell, ["00", "11"]),
    ]

    noise_strengths = [0.0, 0.01, 0.03, 0.05, 0.1]
    rows: list[dict] = []

    for circuit_type, circuit, correct_outcomes in circuits:
        coupling_map = build_coupling_maps(circuit.num_qubits)["ring"]
        transpiled = transpile_circuit(
            circuit,
            optimization_level=1,
            coupling_map=coupling_map,
            layout_strategy="default",
        )
        for strength in noise_strengths:
            noise_model = _build_noise_model(strength, min(2 * strength, 1.0))
            simulator = AerSimulator(noise_model=noise_model)
            counts = _run_counts(transpiled, simulator, shots)

            rows.append(
                {
                    "circuit_type": circuit_type,
                    "noise_strength": strength,
                    "two_qubit_strength": min(2 * strength, 1.0),
                    "fidelity": calculate_fidelity(counts, correct_outcomes),
                }
            )

    save_csv(rows, f"{output_dir}/raw_data/exp3_noise_analysis.csv")
    plot_noise_vs_fidelity(rows, f"{output_dir}/plots/exp3_noise_fidelity.png")
    refresh_default_report(output_dir)

    return rows
