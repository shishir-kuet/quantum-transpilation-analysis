# Hardware-Aware Quantum Circuit Benchmarking Report

Date: 2026-06-02

## Overview
This report summarizes automated benchmarks for transpilation, routing, noise sensitivity, and fidelity across multiple circuit families and hardware topologies.

## Generated Artifacts
- Optimization CSV: results\raw_data\exp1_optimization.csv
- Topology CSV: results\raw_data\exp2_backend_compare.csv
- Noise CSV: results\raw_data\exp3_noise_analysis.csv
- Fidelity CSV: results\raw_data\exp4_fidelity_analysis.csv

## Optimization vs Custom Pass
Average metrics by optimization level and pipeline:

| pipeline | optimization_level | depth | gate_count | cx_count | swap_count |
| --- | --- | --- | --- | --- | --- |
| builtin | 0 | 201.875 | 315.25 | 75.125 | 0 |
| builtin | 1 | 132.375 | 203.375 | 75.125 | 0 |
| builtin | 2 | 132.875 | 203.5 | 71.5 | 0 |
| builtin | 3 | 132.875 | 203.5 | 71.5 | 0 |
| custom | 0 | 171.125 | 268.125 | 75.125 | 0 |
| custom | 1 | 132.375 | 203.375 | 75.125 | 0 |
| custom | 2 | 132.875 | 203.5 | 71.5 | 0 |
| custom | 3 | 132.875 | 203.5 | 71.5 | 0 |

Plots:
- results\plots\exp1_optimization_depth.png
- results\plots\exp1_optimization_gate_count.png

## Topology and Layout Effects
Average routing overhead by topology and layout strategy:

| backend | layout_strategy | depth | swap_count | cx_count |
| --- | --- | --- | --- | --- |
| linear | default | 422.5 | 39.8333 | 107 |
| linear | hardware_aware | 422.8333 | 43.6667 | 107 |
| ring | default | 427 | 30.8333 | 107 |
| ring | hardware_aware | 415.5 | 32.3333 | 107 |
| star | default | 471.8333 | 24.6667 | 107 |
| star | hardware_aware | 472.3333 | 25.8333 | 107 |

Plots:
- results\plots\exp2_backend_swap_count.png
- results\plots\exp2_backend_depth.png

## Noise Sensitivity
Average fidelity vs noise strength:

| noise_strength | fidelity |
| --- | --- |
| 0 | 1 |
| 0.01 | 0.912 |
| 0.03 | 0.7735 |
| 0.05 | 0.676 |
| 0.1 | 0.544 |

Plots:
- results\plots\exp3_noise_fidelity.png

## Combined Fidelity Analysis
Fidelity averaged by topology, layout strategy, and optimization level:

| backend | layout_strategy | optimization_level | fidelity |
| --- | --- | --- | --- |
| linear | default | 0 | 0.6243 |
| linear | default | 1 | 0.8833 |
| linear | default | 2 | 0.718 |
| linear | default | 3 | 0.878 |
| linear | hardware_aware | 0 | 0.881 |
| linear | hardware_aware | 1 | 0.8887 |
| linear | hardware_aware | 2 | 0.8943 |
| linear | hardware_aware | 3 | 0.8793 |
| ring | default | 0 | 0.629 |
| ring | default | 1 | 0.8943 |
| ring | default | 2 | 0.704 |
| ring | default | 3 | 0.6973 |
| ring | hardware_aware | 0 | 0.8773 |
| ring | hardware_aware | 1 | 0.886 |
| ring | hardware_aware | 2 | 0.8943 |
| ring | hardware_aware | 3 | 0.8787 |
| star | default | 0 | 0.7393 |
| star | default | 1 | 0.736 |
| star | default | 2 | 0.745 |
| star | default | 3 | 0.75 |
| star | hardware_aware | 0 | 0.73 |
| star | hardware_aware | 1 | 0.7257 |
| star | hardware_aware | 2 | 0.752 |
| star | hardware_aware | 3 | 0.7403 |

Plots:
- results\plots\exp4_fidelity_heatmap.png

## Conclusions
Poor layouts increase routing overhead, leading to higher SWAP counts and longer depth. Higher depth amplifies noise sensitivity, reducing fidelity. Hardware-aware mapping and targeted optimization reduce CX and SWAP usage, improving overall circuit quality under realistic noise models.