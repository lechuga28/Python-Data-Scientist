# INSTALAR MATPLOTLIB 

import numpy as np
import matplotlib.pyplot as plt

meses = np.array(['E', 'F', 'M', 'A', 'M'])
ventas = np.array([20, 25, 30, 28, 35])

plt.figure(figsize=(8, 6))
plt.plot(meses, ventas, marker='o', color='blue')
plt.title('Ventas mensuales de un producto')
plt.xlabel('Meses')
plt.ylabel('Ventas (en miles de unidades)')
plt.show()

horas_estudio = [1, 2, 3, 4, 5, 6, 7, 8]
puntaje_examen = [55, 60, 65, 70, 75, 80, 85, 90]

plt.figure(figsize=(8, 6))
plt.scatter(horas_estudio, puntaje_examen, color='green')
plt.title('Relación entre horas estudiadas y el puntaje')
plt.xlabel('Horas de estudio')
plt.ylabel('Puntaje del examen')
plt.show()