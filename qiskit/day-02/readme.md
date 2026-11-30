## Day 2  three ciruit gates

## objective-1
to create circuit using 3 gates using qiskit and simulate
in this experiments have used 3 gates named 
 * X gate
 * H gate
 * CNOT GATE

##  OUTPUT-1

      ┌───┐     ┌─┐   
q_0: ┤ H ├──■──┤M├───
     ├───┤┌─┴─┐└╥┘┌─┐
q_1: ┤ X ├┤ X ├─╫─┤M├
     └───┘└───┘ ║ └╥┘
c: 2/═══════════╩══╩═
                0  1
Measurements results {'01': 533, '10': 491}

## Objective -2

to create and simulate using H gate and cnot gate for entangled states by using 2 qubits
it is simulated using 1024 shots

##  OUTPUT-2

     ┌───┐     
q_0: ┤ H ├──■──
     └───┘┌─┴─┐
q_1: ─────┤ X ├
          └───┘
c: 2/══════════

Measurement results: {'11': 529, '00': 495}