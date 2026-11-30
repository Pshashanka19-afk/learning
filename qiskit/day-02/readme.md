# Day 02: Multi-Qubit Circuit & Entanglement (H, X, CNOT)

### 1. What I Did / Objective
Built a 2-qubit quantum circuit using a combination of **Hadamard ($H$)**, **Pauli-$X$**, and **Controlled-NOT ($CNOT$)** gates to create an entangled Bell state $|\Psi^+\rangle$, simulated it with `AerSimulator`, and exported circuit and histogram visualizations.

---

### 2. How It Works (In Plain English)
- **Initialized:** Created a circuit with 2 qubits ($q_0, q_1$) and 2 classical bits. Both qubits start at $|0\rangle$.
- **Hadamard on $q_0$ (`qc.h(0)`):** Puts $q_0$ into a $50/50$ superposition.
- **Pauli-$X$ on $q_1$ (`qc.x(1)`):** Flips $q_1$ from $|0\rangle$ to $|1\rangle$.
- **$CNOT$ ($q_0 \to q_1$):** Controlled by $q_0$; if $q_0$ is 1, it flips $q_1$ back to 0. This entangles the two qubits into the Bell state:
  $$\frac{|01\rangle + |10\rangle}{\sqrt{2}}$$
- **Transpilation & Simulation:** Optimized the circuit for `AerSimulator()` and ran 1,024 shots.

---

### 3. Output / Results

**Circuit Diagram:**
```text
     ┌───┐     ┌─┐   
q_0: ┤ H ├──■──┤M├───
     ├───┤┌─┴─┐└╥┘┌─┐
q_1: ┤ X ├┤ X ├─╫─┤M├
     └───┘└───┘ ║ └╥┘
c: 2/═══════════╩══╩═
                0  1 
```

**Measurement Counts (1024 shots):**
```python
{'10': 515, '01': 509}
```
*(Notice states `'00'` and `'11'` never appear, proving the two qubits are perfectly correlated/entangled).*

---

### 4. What I Learned / Mistakes Made
- **Qiskit Bit Ordering:** Qiskit displays bitstrings in little-endian order ($|q_1 q_0\rangle$).
- **Python Bug (Class vs Instance):** Writing `simulator = AerSimulator` passed the uninstantiated class instead of `AerSimulator()`, causing `TypeError: '>' not supported between instances of 'int' and 'property'` during transpilation.
- **File Path Syntax:** Matplotlib `.savefig()` requires a string filename (`"histogram.png"`), otherwise Python treats it as variable attribute access.
