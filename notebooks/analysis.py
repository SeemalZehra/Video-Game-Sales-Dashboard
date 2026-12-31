
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../data/vgsales.csv")

# Explore dataset
print("Dataset Shape:", df.shape)

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

# Top 10 selling games
print("\nTop 10 Games:")
print(
    df.nlargest(10, "Global_Sales")[
        ["Name", "Platform", "Genre", "Global_Sales"]
    ]
)

# Sales by genre
print("\nSales by Genre:")
print(df.groupby("Genre")["Global_Sales"].sum().sort_values(ascending=False))

# Games released each year
print("\nGames Released by Year:")
print(df["Year"].value_counts().sort_index())
