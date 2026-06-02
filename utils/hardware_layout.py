from __future__ import annotations

import itertools
from typing import Iterable

import numpy as np
from qiskit.transpiler import CouplingMap


def _interaction_frequencies(circuit) -> np.ndarray:
    num_qubits = circuit.num_qubits
    frequencies = np.zeros((num_qubits, num_qubits), dtype=float)
    qubit_index = {qubit: index for index, qubit in enumerate(circuit.qubits)}

    for instruction, qargs, _ in circuit.data:
        if instruction.name != "cx" or len(qargs) != 2:
            continue
        control = qubit_index[qargs[0]]
        target = qubit_index[qargs[1]]
        frequencies[control, target] += 1.0
        frequencies[target, control] += 1.0

    return frequencies


def _mapping_cost(mapping: list[int], frequencies: np.ndarray, distances: np.ndarray) -> float:
    cost = 0.0
    size = len(mapping)
    for i in range(size):
        for j in range(i + 1, size):
            if frequencies[i, j] <= 0:
                continue
            cost += frequencies[i, j] * distances[mapping[i], mapping[j]]
    return cost


def _centrality_scores(distances: np.ndarray) -> list[tuple[int, float]]:
    scores: list[tuple[int, float]] = []
    for index in range(distances.shape[0]):
        scores.append((index, float(distances[index].sum())))
    return scores


def _greedy_initial_mapping(
    interaction_weights: Iterable[tuple[int, float]],
    centrality_scores: Iterable[tuple[int, float]],
) -> list[int]:
    sorted_logical = [idx for idx, _ in sorted(interaction_weights, key=lambda x: -x[1])]
    sorted_physical = [idx for idx, _ in sorted(centrality_scores, key=lambda x: x[1])]

    mapping = [-1] * len(sorted_logical)
    for logical_idx, physical_idx in zip(sorted_logical, sorted_physical, strict=False):
        mapping[logical_idx] = physical_idx

    return mapping


def _local_search(
    mapping: list[int],
    frequencies: np.ndarray,
    distances: np.ndarray,
    max_passes: int = 4,
) -> list[int]:
    best = mapping[:]
    best_cost = _mapping_cost(best, frequencies, distances)

    for _ in range(max_passes):
        improved = False
        for i, j in itertools.combinations(range(len(best)), 2):
            candidate = best[:]
            candidate[i], candidate[j] = candidate[j], candidate[i]
            candidate_cost = _mapping_cost(candidate, frequencies, distances)
            if candidate_cost + 1e-9 < best_cost:
                best = candidate
                best_cost = candidate_cost
                improved = True
        if not improved:
            break

    return best


def build_hardware_aware_layout(circuit, coupling_map: CouplingMap) -> list[int]:
    if circuit.num_qubits != coupling_map.size():
        raise ValueError("circuit and coupling map must have the same size")

    frequencies = _interaction_frequencies(circuit)
    interaction_weights = [
        (index, float(frequencies[index].sum())) for index in range(circuit.num_qubits)
    ]

    distances = np.array(coupling_map.distance_matrix)
    centrality_scores = _centrality_scores(distances)

    mapping = _greedy_initial_mapping(interaction_weights, centrality_scores)
    mapping = _local_search(mapping, frequencies, distances)

    if any(value < 0 for value in mapping):
        raise ValueError("failed to build a valid layout mapping")

    return mapping
