#Reflection

# 1) A boolean filter allows me to select rows that meet a specific condition. For example, I can filter a sales dataset to show only transactions from the South region.

# 2) df["revenue"] returns a Series, while df[["revenue"]] returns a DataFrame containing one column. This matters when performing operations that require a two-dimensional DataFrame.

# 3) I would choose pandas because it allows me to automate repetitive data analysis tasks. Instead of manually filtering and calculating information in Excel, I can run the same script on updated datasets.


import pandas as pd
from pathlib import Path


# Exercise 1 - Load it
print("\nExercise 1")

df = pd.read_csv("data/retail_sales.csv")

print("First five rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)


# Exercise 2 - Filter by region
print("\nExercise 2")

south = df[df["region"] == "South"]

print("Number of South orders:", len(south))
print(south.head())


# Exercise 3 - Top 5 by revenue
print("\nExercise 3")

top_five = df.sort_values(
    "revenue", ascending=False
).head(5)

print(top_five)

# The original index values are preserved after sorting.


# Exercise 4 - Two-condition filter
print("\nExercise 4")

big_south = df[
    (df["region"] == "South") &
    (df["revenue"] > 1000)
]

print("Number of qualifying orders:", len(big_south))
print(big_south.head())


# Exercise 5 - A new column
print("\nExercise 5")

df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())

mean_price = df["per_unit"].mean()

print(f"Mean per-unit price: ${mean_price:.2f}")


# Exercise 6 - Unique values
print("\nExercise 6")

print("Unique regions:")
print(df["region"].unique())

print("\nRegion counts:")
print(df["region"].value_counts())


# Exercise 7 - Select columns
print("\nExercise 7")

selected = df[["region", "product", "revenue"]]

print("Selected DataFrame shape:", selected.shape)
print(selected.head())


# Exercise 8 - Save
print("\nExercise 8")

df.to_csv("data/explored.csv", index=False)

print("Explored CSV saved successfully.")
print("File exists:", Path("data/explored.csv").exists())

with open("data/explored.csv", "r") as file:
    print("CSV header:", file.readline().strip())
