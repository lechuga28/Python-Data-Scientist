import numpy as np
escalar = np.array(42)
print(type(escalar))
print(escalar)

#arrays de una sola dimension
vector = np.array([34,59,3,2,3,55,67,32,85])
print("Vector: ",vector)

#NOTA: PARA SABER CUANTAS DIMENSIONES TIENES FIJATE EN EL NUMERO DE CORCHETES QUE TIENES. 
matriz = np.array([[1,2,3], [4,5,6],[7,8,9]])
print("Matriz:\n",matriz)

#tensor o multiples dimensiones
tensor = np.array([[[1,2],[3,4], [5,6],[7,8]]])
print("Tensor:\n",tensor)

#array creado por numpy
arrary_arrange = np.arange(10) #Imprime valores de 0 hasta n-1
print("Array creado por numpy:",arrary_arrange)


#Matriz identidad creada por numpy
eyeMatriz = np.eye(6) #El numero indica nxn es decir en este caso n=6 6x6
print("Matriz identirdad:\n",eyeMatriz)

#matriz diagonal 
mtzDiagonal = np.diag([1,2,3,4,5,6])
print("Matriz diagonal:\n",mtzDiagonal)

#tipo  de dato del array
array = np.array([[1,2,3], [4,5,6]])
print("Dimensiones del array:",array.ndim)
print(array.shape)
print(array.dtype)

#suma total del array
array = np.array([[1,2,3], [4,5,6]])
add = np.sum(array)
print("Suma del array: ", add) #suma total de todos los elementos del array

#media del array 
array = np.array([[1,2,3], [4,5,6]])
mean = np.mean(array)
print("Media: ", mean)

#Desviacion estandar del array o de la matriz
std = np.std(array)
print("Desviación estandar: ", std)

#SUMA DE MATRICES 

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

suma = A + B
print("Suma de matrices:\n", suma)

#Multiplicaicon de matrices
producto = np.dot(A, B)
print("Producto de matrices:\n", producto)

# Determinante
determinante = np.linalg.det(A)
print("Determinante de A:", determinante)

#Matriz inversa
inversa = np.linalg.inv(A)
print("Inversa de A:\n", inversa)

#Valores y vectores propios 
valores_propios, vectores_propios = np.linalg.eig(A)
print("Valores propios de A:\n", valores_propios)
print("Vectores propios de A:\n", vectores_propios)

#Resolución de sistemas de ecuaciones lineales
B = np.array([1, 2])
X = np.linalg.solve(A, B)
print("Solución del sistema AX = B:\n", X)

#Multipliacion de arrays con diferente dimension 
a = np.array([1.0, 2.0, 3.0])
b = 2.0
nuevo = a * b
print(nuevo)


#------------ II ----------

# Supongamos que tenemos la variable 'respuestas' con las opiniones de los clientes
respuestas = np.array(['bueno', 'excelente', 'malo', 'bueno', 'excelente', 'bueno', 'malo', 'excelente'])

# Utilizamos el método unique para encontrar los elementos únicos
elementos_unicos = np.unique(respuestas)
print(elementos_unicos)

# Contar las frecuencias de los elementos únicos
elementos_unicos, conteos = np.unique(respuestas, return_counts=True)
print(elementos_unicos)
print(conteos)

x = np.arange(10)
vista = x[1:3]

print(x)
print(vista)

# Modificar la vista
x[1:3] = [10, 11]
print(x)
print(vista)
# Crear una copia de la porción del array
copia = x[1:3].copy()

# Hacer cambios en el array original
x[1:3] = [12, 13]
print(x)
print(copia)