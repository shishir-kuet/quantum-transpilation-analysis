from qiskit.transpiler import CouplingMap


def build_coupling_maps(num_qubits: int) -> dict[str, CouplingMap]:
    if num_qubits < 2:
        raise ValueError("num_qubits must be at least 2")

    linear_edges = [(index, index + 1) for index in range(num_qubits - 1)]
    ring_edges = linear_edges + [(num_qubits - 1, 0)]
    star_edges = [(0, index) for index in range(1, num_qubits)]

    return {
        "linear": CouplingMap(linear_edges),
        "ring": CouplingMap(ring_edges),
        "star": CouplingMap(star_edges),
    }
