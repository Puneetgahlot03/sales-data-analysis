import pandas as pd
import matplotlib.pyplot as plt

#Load data
df = pd.read_csv("sales.csv")
                 
print("Dataset:")
print(df)

# Create total column
df["total"] = df["price"] * df["quantity"]

#Total revenue
print("\nTotal Revenue:",df["total"].sum())
# Product-wise sales
print("n\Sales by Product:")
print(df.groupby("product")["total"].sum())

# Convert date
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.month

# Monthly sales 
monthly = df.groupby("month")["total"].sum()

print("\nMonthly Sales:")
print(monthly)

# Plot graph
monthly.plot(kind="bar")
plt.title("Monthly Sales")
plt.xlabel("Revenue")
plt.show()
df.to_csv("output.csv", index=False)