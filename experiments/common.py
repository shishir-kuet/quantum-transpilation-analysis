from __future__ import annotations

from qiskit import transpile
from qiskit.transpiler import CouplingMap

from utils.custom_optimizer import optimize_circuit
from utils.hardware_layout import build_hardware_aware_layout

BASIS_GATES = ["rz", "sx", "cx", "swap"]


def transpile_circuit(
    circuit,
    optimization_level: int,
    coupling_map: CouplingMap | None = None,
    layout_strategy: str = "default",
    routing_method: str = "sabre",
    seed: int | None = None,
):
    if coupling_map is not None:
        if layout_strategy == "hardware_aware":
            initial_layout = build_hardware_aware_layout(circuit, coupling_map)
            return transpile(
                circuit,
                basis_gates=BASIS_GATES,
                coupling_map=coupling_map,
                initial_layout=initial_layout,
                layout_method="trivial",
                routing_method=routing_method,
                optimization_level=optimization_level,
                seed_transpiler=seed,
            )

        return transpile(
            circuit,
            basis_gates=BASIS_GATES,
            coupling_map=coupling_map,
            layout_method="sabre",
            routing_method=routing_method,
            optimization_level=optimization_level,
            seed_transpiler=seed,
        )

    return transpile(
        circuit,
        basis_gates=BASIS_GATES,
        optimization_level=optimization_level,
        seed_transpiler=seed,
    )


def apply_custom_optimizer(circuit):
    return optimize_circuit(circuit)
