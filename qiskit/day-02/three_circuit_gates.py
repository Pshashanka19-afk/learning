from numpy import histogram
from qiskit.result import counts
from qiskit import QuantumCircuit,transpile, result
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
 
qc=QuantumCircuit(2,2)
qc.h(0)
qc.x(1)
qc.cx(0,1)
qc.measure([0,1],[0,1])
print(qc.draw(output="text"))
qc.draw(output="mpl",filename="circuit.png")
simulator=AerSimulator()
compiledcircuit=transpile(qc,simulator)
job=simulator.run(compiledcircuit,shots=1024)
result=job.result()
counts=result.get_counts()
print("Measurements results",counts)
plot_histogram(counts).savefig(histogram.png)

