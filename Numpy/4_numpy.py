import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Suma de matrices
sum = A + B
print(sum)

# Resta de matrices
resta = A - B
print(resta)

# Producto matricial
producto = np.dot(A, B)
print(producto)

# Determinante
determinante = np.linalg.det(A)
print(determinante)

# Inversa
inversa = np.linalg.inv(A)
print(inversa)

# Resolver sistema de ecuaciones lineales
B = np.array([9, 11])
X = np.linalg.solve(A, B)
print(X)