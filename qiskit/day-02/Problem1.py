from qiskit import QuantumCircuit,  transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

qc=QuantumCircuit(2,2)
qc.h(0)
qc.cx(0,1)
print(qc.draw(output="text"))
qc.measure([0,1],[1,0])
simulator = AerSimulator()

compiled_circuit = transpile(qc, simulator)

job = simulator.run(compiled_circuit, shots=1024)

result = job.result()

counts = result.get_counts()

print("Measurement results:", counts)




