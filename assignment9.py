import numpy as np

print("Enter elements for 5x3 matrix:")

# Input for 5x3 matrix
A = []
for i in range(5):
    row = list(map(int, input(f"Enter row {i+1} (3 elements): ").split()))
    A.append(row)

A = np.array(A)

print("\nEnter elements for 3x2 matrix:")

# Input for 3x2 matrix
B = []
for i in range(3):
    row = list(map(int, input(f"Enter row {i+1} (2 elements): ").split()))
    B.append(row)

B = np.array(B)

# Matrix Multiplication
result = np.dot(A, B)

# Output
print("\nMatrix A (5x3):\n", A)
print("\nMatrix B (3x2):\n", B)
print("\nProduct Matrix (5x2):\n", result)