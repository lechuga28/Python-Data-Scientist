import pandas as pd
path = 'C:/Users/Lechuga/Downloads/Python Data Scientist/DataSets/online_retail.csv'
retail_data = pd.read_csv(path)
#print(type(retail_data))
#print(retail_data)

columns_names = retail_data.columns
print(columns_names)

num_rows, num_columns = retail_data.shape
print('Numero de filas:', num_rows)
print('Numero de columnas:', num_columns)

daily_sales = retail_data['Quantity']

# Resumen estadístico
summary = daily_sales.describe()
print("Resumen estadístico:\n", summary)

#MEDIA DE UNA SOLA COLUMNA
mean_value = daily_sales.mean()
print("Media de Quantity:", mean_value)

#MEDIANA DE UNA SOLA COLUMNA
median_value = retail_data['Quantity'].median()
print("Mediana de Quantity:", median_value)

#SUMA DE UNA SOLA COLUMNA 
total_sum = retail_data['Quantity'].sum()
print("Suma de Quantity:", total_sum)

#CONTEO DE VALORES 
count_values = retail_data['Quantity'].count()
print("Conteo de Quantity:", count_values)

#DESVIACION ESTANDAR 
std_dev = retail_data['Quantity'].std()
print("Desviación estándar de Quantity:", std_dev)

#VARIANZA 
variance = retail_data['Quantity'].var()
print("Varianza de Quantity:", variance)

#MINIMO 
min_value = retail_data['Quantity'].min()
print("Mínimo de Quantity:", min_value)

#MAXIMO 
max_value = retail_data['Quantity'].max()
print("Máximo de Quantity:", max_value)

#PRODUCTO 
prod_value = retail_data['Quantity'].prod()
print("Producto de Quantity:", prod_value)



