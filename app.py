
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Video Game Sales Dashboard",
    page_icon="🎮",
    layout="wide"
)

# Dashboard title
st.title("🎮 Video Game Sales Analysis Dashboard")
st.write("Explore global video game sales, genres, platforms and release trends.")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/vgsales.csv")
    return df

df = load_data()

# Clean dataset
df = df.drop_duplicates()
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df = df.dropna(subset=["Year"])
df["Year"] = df["Year"].astype(int)

sales_columns = ["NA_Sales", "EU_Sales", "JP_Sales",
                 "Other_Sales", "Global_Sales"]

for col in sales_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=sales_columns)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

genres = st.sidebar.multiselect(
    "Select Genre",
    options=sorted(df["Genre"].dropna().unique()),
    default=sorted(df["Genre"].dropna().unique())
)

platforms = st.sidebar.multiselect(
    "Select Platform",
    options=sorted(df["Platform"].dropna().unique()),
    default=sorted(df["Platform"].dropna().unique())
)

min_year = int(df["Year"].min())
max_year = int(df["Year"].max())

year_range = st.sidebar.slider(
    "Release Year",
    min_year,
    max_year,
    (min_year, max_year)
)

min_sales = float(df["Global_Sales"].min())
max_sales = float(df["Global_Sales"].max())

sales_range = st.sidebar.slider(
    "Global Sales Range (Millions)",
    min_sales,
    max_sales,
    (min_sales, max_sales)
)

search = st.sidebar.text_input("Search Game Name")

if st.sidebar.button("Reset Filters"):
    st.rerun()

# Apply all filters
filtered = df[
    (df["Genre"].isin(genres)) &
    (df["Platform"].isin(platforms)) &
    (df["Year"].between(year_range[0], year_range[1])) &
    (df["Global_Sales"].between(sales_range[0], sales_range[1]))
]

if search:
    filtered = filtered[
        filtered["Name"].str.contains(search, case=False, na=False)
    ]

# KPI cards
st.subheader("Key Performance Indicators")

c1, c2, c3 = st.columns(3)

c1.metric("Total Games", f"{len(filtered):,}")
c2.metric("Total Global Sales", f"{filtered['Global_Sales'].sum():,.2f} M")
c3.metric("Average Global Sales", f"{filtered['Global_Sales'].mean():.2f} M")

st.divider()

if filtered.empty:
    st.warning("No games match your selected filters.")
    st.stop()

# Chart 1: Pie chart
st.subheader("1. Global Sales by Genre")
genre_sales = filtered.groupby("Genre")["Global_Sales"].sum()

fig, ax = plt.subplots()
ax.pie(genre_sales, labels=genre_sales.index, autopct="%1.1f%%")
ax.set_title("Global Sales Distribution by Genre")
st.pyplot(fig)
plt.close(fig)

# Chart 2: Histogram
st.subheader("2. Global Sales Distribution")
fig, ax = plt.subplots()
sns.histplot(filtered["Global_Sales"], bins=30, kde=True, ax=ax)
ax.set_title("Distribution of Global Video Game Sales")
ax.set_xlabel("Global Sales (Millions)")
ax.set_ylabel("Number of Games")
st.pyplot(fig)
plt.close(fig)

# Chart 3: Line chart
st.subheader("3. Sales Trend Over Years")
year_sales = filtered.groupby("Year")["Global_Sales"].sum()

fig, ax = plt.subplots()
ax.plot(year_sales.index, year_sales.values, marker="o")
ax.set_title("Global Sales by Release Year")
ax.set_xlabel("Year")
ax.set_ylabel("Sales (Millions)")
ax.grid(True)
st.pyplot(fig)
plt.close(fig)

# Chart 4: Bar chart
st.subheader("4. Sales by Platform")
platform_sales = filtered.groupby("Platform")["Global_Sales"].sum().sort_values(ascending=False).head(10)

fig, ax = plt.subplots()
platform_sales.plot(kind="bar", ax=ax)
ax.set_title("Top 10 Platforms by Global Sales")
ax.set_xlabel("Platform")
ax.set_ylabel("Sales (Millions)")
plt.xticks(rotation=45)
st.pyplot(fig)
plt.close(fig)

# Chart 5: Scatter plot
st.subheader("5. North American vs European Sales")
fig, ax = plt.subplots()
sns.scatterplot(
    data=filtered,
    x="NA_Sales",
    y="EU_Sales",
    hue="Genre",
    alpha=0.6,
    ax=ax
)
ax.set_title("Regional Sales Relationship")
ax.set_xlabel("North American Sales (Millions)")
ax.set_ylabel("European Sales (Millions)")
st.pyplot(fig)
plt.close(fig)

# Chart 6: Box plot
st.subheader("6. Sales Distribution by Genre")
fig, ax = plt.subplots()
sns.boxplot(data=filtered, x="Genre", y="Global_Sales", ax=ax)
ax.set_title("Global Sales Distribution by Genre")
ax.set_xlabel("Genre")
ax.set_ylabel("Sales (Millions)")
plt.xticks(rotation=45)
st.pyplot(fig)
plt.close(fig)

# Chart 7: Heatmap
st.subheader("7. Sales Correlation Heatmap")
fig, ax = plt.subplots(figsize=(8, 5))
corr = filtered[sales_columns].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
ax.set_title("Correlation Between Regional and Global Sales")
st.pyplot(fig)
plt.close(fig)

# Chart 8: Area chart
st.subheader("8. Yearly Global Sales Area Chart")
fig, ax = plt.subplots()
ax.fill_between(year_sales.index, year_sales.values, alpha=0.5)
ax.plot(year_sales.index, year_sales.values)
ax.set_title("Yearly Global Sales")
ax.set_xlabel("Year")
ax.set_ylabel("Sales (Millions)")
st.pyplot(fig)
plt.close(fig)

# Chart 9: Count plot
st.subheader("9. Number of Games by Genre")
fig, ax = plt.subplots()
sns.countplot(data=filtered, x="Genre", order=filtered["Genre"].value_counts().index, ax=ax)
ax.set_title("Number of Video Games in Each Genre")
ax.set_xlabel("Genre")
ax.set_ylabel("Number of Games")
plt.xticks(rotation=45)
st.pyplot(fig)
plt.close(fig)

# Chart 10: Violin plot
st.subheader("10. Sales Distribution Across Top Platforms")
top_platforms = filtered["Platform"].value_counts().head(8).index
violin_data = filtered[filtered["Platform"].isin(top_platforms)]

fig, ax = plt.subplots(figsize=(10, 5))
sns.violinplot(data=violin_data, x="Platform", y="Global_Sales", ax=ax)
ax.set_title("Global Sales Distribution by Platform")
ax.set_xlabel("Platform")
ax.set_ylabel("Sales (Millions)")
st.pyplot(fig)
plt.close(fig)

# Data preview
st.subheader("Dataset Preview")
st.dataframe(filtered.head(100), use_container_width=True)
