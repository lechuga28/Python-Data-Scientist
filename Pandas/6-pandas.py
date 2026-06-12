import pandas as pd
path = 'C:/Users/Lechuga/Downloads/Python Data Scientist/DataSets/online_retail.csv'
retail_data = pd.read_csv(path)

df = pd.read_csv(path)  # Cambia 'data.csv' al nombre de tu archivo
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
print(df.head())

df['HighValue'] = df['TotalPrice'] > 100
print(df[['HighValue']].head(10))

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
print(df.info())

df['DiscountedPrice'] = df['UnitPrice'].apply(lambda x: x * 0.9)
print(df[['UnitPrice', 'DiscountedPrice']].head())

def categorize_price(price):
    if price > 50:
        return 'High'
    elif price < 20:
        return 'Low'
    return 'Medium'

df['PriceCategory'] = df['UnitPrice'].apply(categorize_price)
print(df[['UnitPrice', 'PriceCategory']].head(10))


country_counts = df['Country'].value_counts()
print(country_counts)

country_totals = df.groupby('Country')['Quantity'].sum()
print(country_totals)

country_stats = df.groupby('Country')['UnitPrice'].agg(['sum', 'mean'])
print(country_stats)

country_stock_totals = df.groupby(['Country', 'StockCode'])['Quantity'].sum()
print(country_stock_totals)

def total_revenue(group):
    return (group['Quantity'] * group['UnitPrice']).sum()

country_revenue = df.groupby('Country').apply(total_revenue)
print(country_revenue)



