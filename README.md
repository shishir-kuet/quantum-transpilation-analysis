# Hardware-Aware Quantum Circuit Benchmarking and Optimization Framework

## Project Overview
This project is a reusable research framework for benchmarking Qiskit transpilation, routing, optimization, and noise sensitivity across multiple circuit families and hardware topologies. It supports Bell, GHZ, and random circuit generation; compares Qiskit optimization levels with a custom optimizer; evaluates layout strategies; and measures fidelity under noise models. Outputs are stored as structured CSVs, plots, and an auto-generated markdown report.

## Key Capabilities
- Circuit generation: Bell, GHZ, and random circuits with configurable qubits and depth.
- Transpilation benchmarking: optimization levels 0-3 with depth, gate count, CX count, and SWAP count.
- Hardware-aware layout: heuristic mapping based on CX interaction frequency.
- Topology analysis: linear, ring, and star coupling maps.
- Custom optimizer: cancels redundant H/X and CX pairs, merges consecutive RZ rotations.
- Noise-aware simulation: depolarizing noise sweeps and fidelity calculations.
- Automated reporting: markdown report summarizing metrics, plots, and conclusions.

## How To Run
1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the CLI menu:

```bash
python main.py
```

Outputs are saved in:
- `results/raw_data` for CSVs
- `results/plots` for figures
- `results/tables` for pivots
- `results/reports` for the markdown report

## Experiment Design
- Optimization benchmark compares built-in optimization levels against a custom pass.
- Topology benchmark contrasts default layout and hardware-aware layout across linear, ring, and star maps.
- Noise analysis evaluates fidelity under multiple depolarizing noise levels.
- Fidelity analysis combines topology, layout, and optimization to quantify noise sensitivity.

## Notes
- The hardware-aware layout uses CX interaction frequency to place heavily interacting logical qubits closer together in the physical topology.
- The custom optimizer is a lightweight peephole pass designed to complement Qiskit’s pipeline.

## Future Work
- Add additional circuit families (QFT, Grover, VQE ansatze).
- Incorporate calibrated IBM backend noise models.
- Extend benchmarking to multi-objective cost functions.
