import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("retail_sales.csv")

print(df.head())

print("\nStatistics:")
print(df.describe())

product_sales = df.groupby("Product")["Sales"].sum()

product_sales.plot(kind='bar')
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

df["Date"] = pd.to_datetime(df["Date"])
sales_trend = df.groupby("Date")["Sales"].sum()

sales_trend.plot()
plt.title("Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.show()