"""Run this to check Python and the libraries are working."""
import sys

import numpy as np
import matplotlib

print(f"Python     {sys.version.split()[0]}")
print(f"NumPy      {np.__version__}")
print(f"matplotlib {matplotlib.__version__}")

# A tiny bit of linear algebra to prove NumPy works: solve Ax = b
A = np.array([[2.0, 1.0], [1.0, 3.0]])
b = np.array([3.0, 5.0])
x = np.linalg.solve(A, b)
print(f"Solved Ax = b, x = {x}  (expected [0.8 1.4])")
print("All good - you're set up.")
