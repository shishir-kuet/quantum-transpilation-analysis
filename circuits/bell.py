from qiskit import QuantumCircuit


def create_bell_circuit(measure: bool = False) -> QuantumCircuit:
    """Create a 2-qubit Bell state circuit."""
    if measure:
        circuit = QuantumCircuit(2, 2)
    else:
        circuit = QuantumCircuit(2)

    circuit.h(0)
    circuit.cx(0, 1)

    if measure:
        circuit.measure([0, 1], [0, 1])

    return circuit
