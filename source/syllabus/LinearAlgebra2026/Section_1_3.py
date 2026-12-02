import sympy as sp
import pprint

# 1. Define your matrix using sp.Matrix
# You can pass it a list of lists representing rows
matrix = sp.Matrix([
    [27.6, 30.2, 162],
    [3100, 6400, 23610],
    [250, 360, 1623]
])

# 2. Compute RREF
rref_matrix, pivots = matrix.rref()

print("Reduced Row Echelon Form:")
pprint.pprint(rref_matrix)

print("\nPivot Column Indices:")
print(pivots)
