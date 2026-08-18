import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("rainfall.csv")
print("Total Rainfall:", df["Rainfall"].sum())
print("Highest Rainfall:", df["Rainfall"].max())
print("Lowest Rainfall:", df["Rainfall"].min())
print("Median:", df["Rainfall"].median())
print("Mode:")
print(df["Rainfall"].mode())
plt.bar(df["Month"], df["Rainfall"])
plt.title("Rainfall")
plt.xlabel("Month")
plt.ylabel("Rainfall")
plt.show()