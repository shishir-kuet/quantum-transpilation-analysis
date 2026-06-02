from experiments import (
    exp1_optimization,
    exp2_backend_compare,
    exp3_noise_analysis,
    exp4_fidelity_analysis,
)

def _menu() -> str:
    print("\nHardware-Aware Quantum Circuit Benchmarking")
    print("1. Run Optimization Benchmark")
    print("2. Run Topology & Layout Benchmark")
    print("3. Run Noise Sensitivity Analysis")
    print("4. Run Fidelity Analysis")
    print("5. Run All Experiments")
    print("0. Exit")
    return input("Select an option: ").strip()


def main() -> None:
    while True:
        choice = _menu()

        if choice == "1":
            exp1_optimization.run_experiment()
        elif choice == "2":
            exp2_backend_compare.run_experiment()
        elif choice == "3":
            exp3_noise_analysis.run_experiment()
        elif choice == "4":
            exp4_fidelity_analysis.run_experiment()
        elif choice == "5":
            exp1_optimization.run_experiment()
            exp2_backend_compare.run_experiment()
            exp3_noise_analysis.run_experiment()
            exp4_fidelity_analysis.run_experiment()
        elif choice == "0":
            break
        else:
            print("Invalid selection. Try again.")


if __name__ == "__main__":
    main()
