"""
Quantum Circuit Depth Optimization using IBM Qiskit Transpiler

This project optimizes quantum circuit depth to improve execution fidelity
and reduce SWAP gate operations on NISQ (Noisy Intermediate-Scale Quantum) devices.

Author: Tondapu Gayathri
GitHub: https://github.com/Gayathri667838
"""

from qiskit import QuantumCircuit, transpile
from qiskit.providers.fake_provider import FakeMumbai
from qiskit_aer import AerSimulator
import time


def build_sample_circuit():
    """
    Builds a sample quantum circuit with multiple entanglements
    to demonstrate depth optimization.
    """
    qc = QuantumCircuit(5, 5)

    # Apply Hadamard gates to create superposition
    qc.h(0)
    qc.h(1)
    qc.h(2)

    # Apply CNOT gates to create entanglement
    qc.cx(0, 1)
    qc.cx(1, 2)
    qc.cx(2, 3)
    qc.cx(3, 4)
    qc.cx(0, 4)

    # Apply rotation gates
    qc.rx(0.5, 0)
    qc.ry(0.3, 1)
    qc.rz(0.7, 2)

    # More entanglement
    qc.cx(1, 3)
    qc.cx(0, 2)

    # Toffoli gate (3-qubit gate — expensive!)
    qc.ccx(0, 1, 2)

    # Measurements
    qc.measure(range(5), range(5))

    return qc


def analyze_circuit(circuit, label="Circuit"):
    """
    Prints circuit analysis: depth, gate count, SWAP count.
    """
    ops = circuit.count_ops()
    depth = circuit.depth()
    swap_count = ops.get('swap', 0)
    total_gates = sum(ops.values())

    print(f"\n📊 {label} Analysis:")
    print(f"   Depth       : {depth}")
    print(f"   Total Gates : {total_gates}")
    print(f"   SWAP Gates  : {swap_count}")
    print(f"   Gate Breakdown: {dict(ops)}")
    return depth, swap_count


def optimize_circuit(circuit, backend, optimization_level):
    """
    Transpiles (optimizes) the circuit for a real quantum backend.

    Args:
        circuit: Original QuantumCircuit
        backend: Target quantum backend
        optimization_level: 0 (none) to 3 (heavy)

    Returns:
        Transpiled circuit
    """
    start = time.time()
    transpiled = transpile(
        circuit,
        backend=backend,
        optimization_level=optimization_level,
        seed_transpiler=42  # for reproducibility
    )
    elapsed = time.time() - start
    print(f"   Transpile time (level {optimization_level}): {elapsed:.3f}s")
    return transpiled


def simulate_circuit(circuit, backend, shots=1024):
    """
    Simulates the circuit and returns measurement counts.
    """
    simulator = AerSimulator.from_backend(backend)
    job = simulator.run(circuit, shots=shots)
    result = job.result()
    counts = result.get_counts()
    return counts


def compare_optimization_levels(original_circuit, backend):
    """
    Compares circuit metrics across all optimization levels (0–3).
    """
    print("\n" + "="*55)
    print("  OPTIMIZATION LEVEL COMPARISON")
    print("="*55)

    results = {}
    for level in range(4):
        print(f"\n🔧 Optimization Level {level}:")
        transpiled = optimize_circuit(original_circuit, backend, level)
        depth, swaps = analyze_circuit(transpiled, f"Level {level} Transpiled")
        results[level] = {"depth": depth, "swaps": swaps}

    return results


def print_summary(original_depth, original_swaps, results):
    """
    Prints a summary table comparing all optimization levels.
    """
    print("\n" + "="*55)
    print("  SUMMARY: Depth & SWAP Reduction")
    print("="*55)
    print(f"{'Level':<10} {'Depth':<10} {'SWAPs':<10} {'Depth Red%':<15} {'SWAP Red%'}")
    print("-"*55)

    for level, data in results.items():
        depth_red = ((original_depth - data['depth']) / original_depth * 100) if original_depth > 0 else 0
        swap_red = ((original_swaps - data['swaps']) / original_swaps * 100) if original_swaps > 0 else 0
        print(f"{level:<10} {data['depth']:<10} {data['swaps']:<10} {depth_red:<15.1f} {swap_red:.1f}")


def main():
    print("╔═══════════════════════════════════════════════════════╗")
    print("║   QUANTUM CIRCUIT DEPTH OPTIMIZATION - IBM Qiskit     ║")
    print("╚═══════════════════════════════════════════════════════╝")

    # Use FakeMumbai as a realistic NISQ backend simulator
    backend = FakeMumbai()
    print(f"\n🖥️  Backend: {backend.name}")
    print(f"   Qubits : {backend.configuration().n_qubits}")

    # Build original circuit
    print("\n🔨 Building sample quantum circuit...")
    original_circuit = build_sample_circuit()

    print("\n📜 Original Circuit:")
    print(original_circuit.draw(output='text'))

    original_depth, original_swaps = analyze_circuit(original_circuit, "Original (Unoptimized)")

    # Compare all optimization levels
    results = compare_optimization_levels(original_circuit, backend)

    # Print summary
    print_summary(original_depth, original_swaps, results)

    # Simulate the best optimized circuit (level 3)
    print("\n\n🚀 Simulating Level 3 Optimized Circuit (1024 shots)...")
    best_circuit = optimize_circuit(original_circuit, backend, 3)
    counts = simulate_circuit(best_circuit, backend, shots=1024)

    # Show top 5 most frequent outcomes
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]
    print("\n📈 Top 5 Measurement Outcomes:")
    for state, count in sorted_counts:
        bar = "█" * (count // 20)
        print(f"   |{state}⟩ : {count:4d} {bar}")

    print("\n✅ Optimization complete!")
    print("   Higher optimization levels reduce circuit depth and SWAP gates,")
    print("   improving execution fidelity on NISQ devices.")


if __name__ == "__main__":
    main()
