import numpy as np

# Create matrices
matrix1 = np.array([[1, 2],
                    [3, 4]])

matrix2 = np.array([[5, 6],
                    [7, 8]])

print("Matrix 1:")
print(matrix1)

print("\nMatrix 2:")
print(matrix2)

# Addition
print("\nAddition:")
print(matrix1 + matrix2)

# Subtraction
print("\nSubtraction:")
print(matrix1 - matrix2)

# Matrix Multiplication
print("\nMatrix Multiplication:")
print(np.dot(matrix1, matrix2))

# Transpose
print("\nTranspose of Matrix1:")
print(matrix1.T)

print("\nTranspose of Matrix2:")
print(matrix2.T)
