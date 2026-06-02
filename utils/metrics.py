def calculate_depth(circuit) -> int:
    return circuit.depth()


def calculate_gate_count(circuit) -> int:
    return int(sum(circuit.count_ops().values()))


def calculate_swap_count(circuit) -> int:
    return int(circuit.count_ops().get("swap", 0))


def calculate_cx_count(circuit) -> int:
    return int(circuit.count_ops().get("cx", 0))


def calculate_fidelity(counts: dict, correct_outcomes: list[str]) -> float:
    total = sum(counts.values())
    if total == 0:
        return 0.0

    correct = sum(counts.get(outcome, 0) for outcome in correct_outcomes)
    return correct / total


def collect_metrics(circuit) -> dict:
    return {
        "depth": calculate_depth(circuit),
        "gate_count": calculate_gate_count(circuit),
        "cx_count": calculate_cx_count(circuit),
        "swap_count": calculate_swap_count(circuit),
    }
