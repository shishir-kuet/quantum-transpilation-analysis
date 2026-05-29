from qiskit import QuantumCircuit


def create_ghz_circuit(num_qubits: int, measure: bool = False) -> QuantumCircuit:
    """Create an n-qubit GHZ state circuit."""
    if num_qubits < 2:
        raise ValueError("num_qubits must be at least 2")

    if measure:
        circuit = QuantumCircuit(num_qubits, num_qubits)
    else:
        circuit = QuantumCircuit(num_qubits)

    circuit.h(0)

    for index in range(num_qubits - 1):
        circuit.cx(index, index + 1)

    if measure:
        circuit.measure(range(num_qubits), range(num_qubits))

    return circuit
