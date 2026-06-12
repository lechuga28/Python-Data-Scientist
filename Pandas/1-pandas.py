import pandas as pd

path = 'C:/Users/Lechuga/Downloads/Python Data Scientist/DataSets/online_retail.csv'
retail_data = pd.read_csv(path)
#print(type(retail_data))
print(retail_data)

"""
 INVESTIGAR OTROS SETS DE DATOS PARA POER CREAR UN PORTAFOLIO Y JUGAR CON LOS DATOS QUE EXISTEN
 TAMBIEN INVESTIGAR QUE INSIGHTHS SE NECESITAN O SE BUSCAN RESOLVER. 
 Para una entrevista crear un portafolio con las preguntas o casos de la vida real que se hacen en las empresas para posterior a eso estar 
 más preparado y poder tener buenas entrevistas o atención a los entrevistadores. 
       """


# Resumen estadístico
summary = retail_data.describe()
print("Resumen estadístico:\\n", summary)

#MEDIA DE UNA SOLA COLUMNA
mean_value = retail_data['Quantity'].mean()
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


