
# 🎮 Video Game Sales Analysis Dashboard

## 1. Project Overview
This project is an interactive Exploratory Data Analysis (EDA) dashboard developed using Python and Streamlit.

It analyzes video game sales across different genres, platforms, publishers, release years, and geographical regions.

## 2. Dataset Information
- Dataset: Global Video Game Sales Dataset
- File: vgsales.csv
- Records: Approximately 16,598
- Features: 11
- Source: https://huggingface.co/datasets/haoxianc/thedevastator_global-video-game-sales

## 3. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

## 4. Data Cleaning
- Removed duplicate records.
- Converted year values into numeric format.
- Removed missing release-year values.
- Converted sales columns into numeric format.
- Removed records with missing sales values.

## 5. Visualizations
The dashboard includes:
1. Pie Chart – Global Sales by Genre
2. Histogram – Global Sales Distribution
3. Line Chart – Sales Trends Over Years
4. Bar Chart – Sales by Platform
5. Scatter Plot – Regional Sales Relationship
6. Box Plot – Sales Distribution by Genre
7. Heatmap – Sales Correlation
8. Area Chart – Yearly Global Sales
9. Count Plot – Number of Games by Genre
10. Violin Plot – Sales Distribution Across Platforms

## 6. Interactive Filters
- Genre selection
- Platform selection
- Release year range
- Global sales range
- Game name search
- Reset filters

## 7. Installation and Execution

Install dependencies:

pip install -r requirements.txt

Run the dashboard:

streamlit run app.py

## 8. Key Performance Indicators
- Total Games
- Total Global Sales
- Average Global Sales

## 9. Conclusion
The dashboard provides an interactive way to explore video game sales patterns and compare genres, platforms, and regional performance.
## 10. Project Findings

- The dataset contains video games from multiple platforms and genres.
- Global sales vary considerably between games.
- Regional sales can be compared across North America, Europe, Japan and other regions.
- The dashboard helps identify popular genres and platforms.
- Release-year analysis helps explore changes in video game sales over time.

## 11. Project Deployment

The dashboard is deployed using Streamlit Community Cloud.

Live Dashboard: [Paste your Streamlit deployment link here]

GitHub Repository: [Paste your GitHub repository link here]
