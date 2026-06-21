import pandas as pd

df = pd.read_csv(
    "data/Sample - Superstore.csv",
    encoding='latin1'
)

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print(df.info())

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

total_orders = df['Order ID'].nunique()

total_quantity = df['Quantity'].sum()

print("Total Sales:", round(total_sales,2))
print("Total Profit:", round(total_profit,2))
print("Total Orders:", total_orders)
print("Total Quantity:", total_quantity)

import matplotlib.pyplot as plt

monthly_sales = df.groupby(
    df['Order Date'].dt.to_period('M')
)['Sales'].sum()

monthly_sales.plot(
    figsize=(12,6)
)

plt.title("Monthly Sales Trend")

plt.savefig(
    "outputs/monthly_sales.png"
)

plt.show()