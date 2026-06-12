import pandas as pd
#PIVOT TABLES 
path = 'C:/Users/Lechuga/Downloads/Python Data Scientist/DataSets/online_retail.csv'
retail_data = pd.read_csv(path)

data_frame = pd.read_csv(path)  # Cambia 'data.csv' al nombre de tu archivo

original_df= data_frame  

# Crear una pivot table
pivot_table = pd.pivot_table(
    data_frame, 
    values='cantidad', 
    index='country', 
    columns='stock code', 
    aggfunc='sum'
)

# Modificar para utilizar la función de media
pivot_table = pd.pivot_table(
    data_frame, 
    values='cantidad', 
    index='country', 
    columns='stock code', 
    aggfunc='mean'
)

# Usar el método stack para apilar datos
stacked_df = original_df.stack()

# Usar el método unstack para desapilar datos
unstacked_df = stacked_df.unstack()

