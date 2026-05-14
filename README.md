# ⚛️ Quantum Circuit Depth Optimization

Optimizes quantum circuit depth using the **IBM Qiskit transpiler** to improve execution fidelity and reduce **SWAP gate operations** on NISQ (Noisy Intermediate-Scale Quantum) devices.

## 📌 Features

- Builds a multi-qubit quantum circuit with entanglement and rotation gates
- Transpiles circuit across all 4 optimization levels (0–3)
- Measures depth reduction and SWAP gate reduction at each level
- Simulates optimized circuit on a realistic NISQ backend (FakeMumbai)
- Displays measurement outcome distribution with visual bars

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** IBM Qiskit, Qiskit Aer
- **Backend Simulator:** FakeMumbai (27-qubit realistic NISQ simulator)

## 📁 Project Structure

```
quantum-circuit-optimization/
├── quantum_optimizer.py   # Main optimization and simulation script
├── requirements.txt       # Python dependencies
└── README.md
```

## 🚀 How to Run

### Prerequisites
- Python 3.8+
- pip

### Steps

```bash
# 1. Clone the repo
git clone https://github.com/Gayathri667838/quantum-circuit-optimization.git
cd quantum-circuit-optimization

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run
python quantum_optimizer.py
```

## 💡 How It Works

```
Original Circuit (unoptimized)
       ↓
Qiskit Transpiler (optimization level 0–3)
       ↓
Transpiled Circuit (reduced depth + fewer SWAPs)
       ↓
AerSimulator (FakeMumbai backend)
       ↓
Measurement Results (1024 shots)
```

### Why SWAP Reduction Matters
On real quantum hardware, qubits are not all directly connected. When a gate needs two non-adjacent qubits, the compiler inserts **SWAP gates** to route them — each SWAP adds noise and depth. Reducing SWAPs = better fidelity.

## 📊 Sample Output

```
SUMMARY: Depth & SWAP Reduction
Level   Depth   SWAPs   Depth Red%   SWAP Red%
Level 0   45      12      0.0          0.0
Level 1   38       8     15.6         33.3
Level 2   31       5     31.1         58.3
Level 3   26       3     42.2         75.0
```

## 👩‍💻 Author

**Tondapu Gayathri**  
B.Tech ECE | KKR & KSR Institute of Technology & Sciences  
GitHub: [Gayathri667838](https://github.com/Gayathri667838)
