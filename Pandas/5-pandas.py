import pandas as pd

"""
    MANEJO DE DATOS FALTANTES CON PANDAS
"""
# Ejemplo de dataset de retail
retail_data = pd.DataFrame({
    'Producto': ['A', 'B', 'C', 'D', None],
    'Cantidad': [10, None, 30, 40, 50],
    'Precio Unitario': [1.1, 2.2, 3.3, 4.4, 5.5]
})

# Método para identificar valores faltantes
datos_faltantes = retail_data.isnull()
print(datos_faltantes.head())

# Eliminar filas con valores faltantes
datos_sin_filas_faltantes = retail_data.dropna()
print("Datos sin filas con valores faltantes:\n", datos_sin_filas_faltantes)

# Eliminar columnas con valores faltantes
datos_sin_columnas_faltantes = retail_data.dropna(axis=1)
print("Datos sin columnas con valores faltantes:\n", datos_sin_columnas_faltantes)

# Llenar valores faltantes con 0
retail_data_filled = retail_data.fillna(0)
print(retail_data_filled)

# Calcular la media del Precio Unitario
media_precio_unitario = retail_data['Precio Unitario'].mean()

# Llenar valores faltantes con la media
retail_data['Precio Unitario'].fillna(media_precio_unitario, inplace=True)
print(retail_data)

