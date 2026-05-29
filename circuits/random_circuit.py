from qiskit.circuit.random import random_circuit


def create_random_circuit(
    num_qubits: int,
    depth: int,
    seed: int | None = None,
    measure: bool = False,
):
    """Create a random circuit with optional measurement."""
    circuit = random_circuit(num_qubits, depth, measure=False, seed=seed)

    if measure:
        circuit.measure_all()

    return circuit
