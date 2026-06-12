import pandas as pd
path = 'C:/Users/Lechuga/Downloads/Python Data Scientist/DataSets/online_retail.csv'
sales_data = pd.read_csv(path)

# Filtrar ventas en Reino Unido
uk_sales = sales_data[sales_data['Country'] == 'United Kingdom']
print(uk_sales)


# Filtrar ventas donde la cantidad sea mayor a 10
high_quantity_sales = sales_data[sales_data['Quantity'] > 10]
print(high_quantity_sales)

# Filtrar ventas altas en Reino Unido
high_uk_sales = sales_data[
    (sales_data['Country'] == 'United Kingdom') & 
    (sales_data['Quantity'] > 40)
]
print(high_uk_sales)

# Filtrar ventas del año 2011
sales_2011 = sales_data[sales_data['InvoiceDate'].dt.year == 2011]
print(sales_2011)

# Filtrar ventas de diciembre de 2010
december_2010_sales = sales_data[
    (sales_data['InvoiceDate'].dt.year == 2010) & 
    (sales_data['InvoiceDate'].dt.month == 12)
]
print(december_2010_sales)