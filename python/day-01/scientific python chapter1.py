# pyrefly: ignore[missing-import]
import scipy
# pyrefly: ignore[missing-import]
from scipy import constants, linalg, integrate
import numpy as np

print("SciPy version:", scipy.__version__)

# Example 1: Physical constants (very useful in quantum!)
print("Planck constant h:", constants.h)

# Example 2: Solve Ax = b using Linear Algebra
A = np.array([[3, 1], [1, 2]])
b = np.array([9, 8])
x = linalg.solve(A, b)
print("Solution x:", x)

# Example 3: Definite integral of x^2 from 0 to 3
result, error = integrate.quad(lambda x: x**2, 0, 3)
print("Integral of x^2 from 0 to 3:", result)