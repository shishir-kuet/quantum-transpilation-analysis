from __future__ import annotations

import math
from typing import Optional

from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import RZGate


def _is_zero_angle(value: object, tol: float = 1e-9) -> bool:
    if isinstance(value, (int, float)):
        return abs(float(value)) <= tol
    return False


def _normalize_angle(value: float) -> float:
    two_pi = 2.0 * math.pi
    normalized = ((value + math.pi) % two_pi) - math.pi
    if abs(normalized) <= 1e-12:
        return 0.0
    return normalized


def _is_unconditional(instruction) -> bool:
    return getattr(instruction, "condition", None) is None


def optimize_circuit(circuit: QuantumCircuit) -> QuantumCircuit:
    optimized = QuantumCircuit(*circuit.qregs, *circuit.cregs, name=circuit.name)
    optimized.global_phase = circuit.global_phase

    new_data: list[tuple] = []

    for instruction, qargs, cargs in circuit.data:
        if not _is_unconditional(instruction):
            new_data.append((instruction, qargs, cargs))
            continue

        if instruction.name in {"h", "x"} and len(qargs) == 1 and not cargs:
            if new_data:
                prev_inst, prev_qargs, prev_cargs = new_data[-1]
                if (
                    prev_inst.name == instruction.name
                    and _is_unconditional(prev_inst)
                    and prev_qargs == qargs
                    and not prev_cargs
                ):
                    new_data.pop()
                    continue
            new_data.append((instruction, qargs, cargs))
            continue

        if instruction.name == "cx" and len(qargs) == 2 and not cargs:
            if new_data:
                prev_inst, prev_qargs, prev_cargs = new_data[-1]
                if (
                    prev_inst.name == "cx"
                    and _is_unconditional(prev_inst)
                    and prev_qargs == qargs
                    and not prev_cargs
                ):
                    new_data.pop()
                    continue
            new_data.append((instruction, qargs, cargs))
            continue

        if instruction.name == "rz" and len(qargs) == 1 and not cargs:
            if new_data:
                prev_inst, prev_qargs, prev_cargs = new_data[-1]
                if (
                    prev_inst.name == "rz"
                    and _is_unconditional(prev_inst)
                    and prev_qargs == qargs
                    and not prev_cargs
                ):
                    prev_param = prev_inst.params[0]
                    curr_param = instruction.params[0]
                    merged_param: Optional[object]

                    if isinstance(prev_param, (int, float)) and isinstance(
                        curr_param, (int, float)
                    ):
                        merged_value = _normalize_angle(float(prev_param) + float(curr_param))
                        if _is_zero_angle(merged_value):
                            new_data.pop()
                            continue
                        merged_param = merged_value
                    else:
                        merged_param = prev_param + curr_param

                    new_data[-1] = (RZGate(merged_param), qargs, cargs)
                    continue
            new_data.append((instruction, qargs, cargs))
            continue

        new_data.append((instruction, qargs, cargs))

    for instruction, qargs, cargs in new_data:
        optimized.append(instruction, qargs, cargs)

    return optimized
