import matplotlib.pyplot as plt

plt.figure(figsize=(8,6))

hours = [2,3,4,5,6,7,8]
exam_scores_student_1 = [55, 60, 65, 70, 75, 80, 85]
exam_scores_student_2 = [50, 58, 63, 69, 74, 78, 83]

plt.plot(hours, exam_scores_student_1, marker='o', color='green', linestyle='-', linewidth = 2 , label = 'Estudiante 1')
plt.plot(hours, exam_scores_student_2, marker='s', color='red', linestyle='--',linewidth = 2, label = 'Estudiante 2')

# Añadir anotación en un punto específico
plt.annotate('Mejora significativa', xy=(5, 70), xytext=(6, 60),
             arrowprops=dict(facecolor='black', shrink=0.05))

# Escalar los ejes para ajustar mejor los datos
plt.ylim(50, 90)  # Escala del eje y
plt.xlim(0, 8)    # Escala del eje x

plt.title('Relación entre horas estudiadas y el puntaje de dos estudiantes')
plt.xlabel('Horas')
plt.ylabel('Puntaje')
#Añadir la leyenda de explicación
plt.legend()

plt.show()


"""

En la visualización de datos, los gráficos de pastel son una herramienta eficaz para representar proporciones dentro de un conjunto de datos.

Una característica importante de estos gráficos es la capacidad de personalizar cómo se muestran los porcentajes de cada segmento. A continuación, exploraremos las diferentes formas de formatear los porcentajes en un gráfico de pastel utilizando el parámetro autopct de la función plt.pie() en matplotlib.

Veremos cómo utilizar cadenas de formato para ajustar la precisión decimal y añadir texto personalizado, así como implementar funciones para un control más detallado sobre la presentación de los datos.

1. Cadenas de Formato (autopct):

    '%1.1f%%': Muestra el porcentaje con un decimal y el símbolo %. Ejemplo: 35.7%.
    '%1.0f%%': Muestra el porcentaje como un número entero sin decimales. Ejemplo: 36%.
    '%1.2f%%': Muestra el porcentaje con dos decimales. Ejemplo: 35.68%.
    '%2.0f%%': Similar a '%1.0f%%', pero reserva más espacio (dos dígitos enteros). Ejemplo: 35% se vería como 35%, pero 5% se vería como 5%.
    '%1.1f': Muestra el porcentaje con un decimal, pero sin el símbolo %. Ejemplo: 35.7.
    '%1.1f units': Personaliza el texto. En este caso, mostraría el porcentaje seguido de la palabra "units". Ejemplo: 35.7 units.

2. Funciones (autopct):

    En lugar de una cadena de formato, puedes pasar una función personalizada a autopct que reciba el valor del porcentaje y devuelva una cadena de texto formateada:

pythonCopiar código
def custom_autopct(pct):
    return f'{pct:.2f}% ({int(round(pct/100.*sum(participacion)))} unidades)'

plt.pie(participacion, labels=productos, autopct=custom_autopct)

    Esta función mostraría tanto el porcentaje con dos decimales como el valor absoluto correspondiente en unidades.

Ejemplo de Uso:

    Mostrar porcentajes con un decimal y símbolo %: autopct='%1.1f%%'
    Mostrar porcentajes como números enteros: autopct='%1.0f%%'
    Mostrar porcentaje y añadir texto personalizado: autopct='%1.1f unidades vendidas'
    Mostrar porcentajes con formato personalizado mediante una función: autopct=custom_autopct

Estos valores permiten personalizar cómo se presentan los datos en tu gráfico de pastel, adaptándolo a tus necesidades específicas.

Personalizar la presentación de los porcentajes en un gráfico de pastel no solo mejora la estética del gráfico, sino que también puede hacer que la información sea más comprensible para el público.

Con estas herramientas, puedes crear gráficos que no solo sean informativos, sino también visualmente atractivos.    

"""