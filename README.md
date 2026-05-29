# Quantum Circuit Transpilation Analysis and Optimization using Qiskit

## Project Overview
This project analyzes how Qiskit transpilation choices affect circuit structure and performance. It compares optimization levels, backend coupling maps, and noise models, then reports depth, gate counts, SWAP counts, and fidelity. The workflow is reproducible and saves data, plots, and tables for further analysis.

## Theory Background
Transpilation transforms a high-level quantum circuit into a device-ready form. The process includes decomposition to basis gates, placement of qubits onto device topology, routing to satisfy connectivity, and optimization passes to reduce cost.

## Transpilation Pipeline
- Decomposition: Convert high-level gates to basis gates such as RZ, SX, and CX.
- Layout: Map logical qubits to physical qubits on a backend coupling map.
- Routing: Insert SWAP gates to satisfy connectivity constraints.
- Optimization: Simplify circuits to reduce depth and gate count.

## How To Run
1. Create a Python 3.13 environment and install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the CLI menu:

```bash
python main.py
```

Outputs are saved in `results/raw_data`, `results/plots`, and `results/tables`.

## Sample Results
- Optimization reduces depth and gate count for the same circuit.
- Backend topology impacts SWAP count and CX count.
- Higher noise strength lowers Bell-state fidelity.

## Future Work
- Add more circuit families (QFT, Grover, VQE ansatze).
- Include hardware-calibrated noise models from IBM backends.
- Extend analysis to multi-objective cost functions.
