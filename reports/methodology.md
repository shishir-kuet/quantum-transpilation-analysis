# Methodology

## Objective
Analyze how transpilation parameters and backend topology affect circuit complexity and output fidelity.

## Experiments
1. Optimization Level Analysis
   - Transpile a fixed GHZ circuit at optimization levels 0 to 3.
   - Record depth and total gate count.
   - Save circuit diagrams for comparison.

2. Backend Comparison
   - Use linear, ring, and star coupling maps.
   - Record depth, gate count, SWAP count, and CX count.

3. Noise Analysis
   - Apply depolarizing noise to 1-qubit and 2-qubit gates.
   - Compare fidelity against ideal simulation.

4. Fidelity Analysis
   - Combine optimization levels, coupling maps, and noise strengths.
   - Compute Bell-state fidelity for each configuration.

## Metrics
- Depth: circuit depth after transpilation.
- Gate Count: total number of operations in the circuit.
- SWAP Count: number of inserted SWAP operations.
- Fidelity: fraction of correct Bell outcomes (00, 11).

## Outputs
- CSV data in `results/raw_data`.
- Plots in `results/plots`.
- Tables in `results/tables`.
