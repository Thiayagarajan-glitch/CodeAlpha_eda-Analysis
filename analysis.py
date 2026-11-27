
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
print("All libraries imported successfully!")
df = pd.read_excel("netflix_titles.xlsx")
print(df.head())
print("\nDataset Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns)
print("\nDataset Information:")
df.info()
print("\nStatistical Summary:")
print(df.describe())

# Data quality analysis 
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Replace missing values in selected columns
df_clean = df.copy()
columns_to_fill = [ "director","cast","country","rating",
    "duration"]
for column in columns_to_fill:
    df_clean[column] = df_clean[column].fillna("Not Available")
print("\nMissing Values After Cleaning:")
print(df_clean.isnull().sum())

# Compare Movies and  TV Shows
content_count = df_clean["type"].value_counts()
print("\nMovies vs TV Shows:")
print(content_count)
content_percentage = (
    df_clean["type"].value_counts(normalize=True) * 100
)
print("\nContent Percentage:")
print(content_percentage.round(2))

# Data visualization
plt.figure(figsize=(8, 5))
content_count.plot(kind="bar")
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("movies_vs_tvshows.png")
plt.show()
# Count titles released in each year
yearly_count = df_clean["release_year"].value_counts().sort_index()
print("\nYear-wise Content Count:")
print(yearly_count)
top_10_years = yearly_count.sort_values(ascending=False).head(10)
print("\nTop 10 Years with Highest Content:")
print(top_10_years)
plt.figure(figsize=(12, 6))
yearly_count.plot(kind="line", marker="o")
plt.title("Netflix Content Release Trends by Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()
plt.savefig("yearly_content_trends.png")
plt.show()
# Analysis content wise contry 
country_data = df_clean[
    df_clean["country"] != "Not Available"
]
country_count = country_data["country"].value_counts()

print("\nTop 10 Countries by Netflix Content:")
print(country_count.head(10))
plt.figure(figsize=(12, 6))
country_count.head(10).plot(kind="bar")
plt.title("Top 10 Countries by Netflix Content")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_10_countries.png")
plt.show()
# Movie distribution analysis 
movies = df_clean[df_clean["type"] == "Movie"].copy()
movies["duration_minutes"] = (movies["duration"].str.extract(r"(\d+)")
    .astype(float))
average_duration = movies["duration_minutes"].mean()
print("\nAverage Movie Duration:")
print(round(average_duration, 2), "minutes")
print("\nMost Common Movie Durations:")
print(movies["duration_minutes"].value_counts().head(10))
plt.figure(figsize=(10, 5))
movies["duration_minutes"].dropna().plot(
    kind="hist", bins=30, edgecolor="black")
plt.title("Distribution of Netflix Movie Durations")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")
plt.tight_layout()
plt.savefig("movie_duration.png")
plt.show()