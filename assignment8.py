import numpy as np

# Generate two 3x3 matrices with random integers (1 to 9)
A = np.random.randint(1, 10, (3, 3))
B = np.random.randint(1, 10, (3, 3))

print("Matrix A:\n", A)
print("Matrix B:\n", B)

# Matrix Addition
addition = A + B
print("\nMatrix Addition:\n", addition)

# Matrix Multiplication
multiplication = np.dot(A, B)
print("\nMatrix Multiplication:\n", multiplication)