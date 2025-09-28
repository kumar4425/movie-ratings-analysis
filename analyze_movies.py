import pandas as pd
import matplotlib.pyplot as plt # pyright: ignore[reportMissingModuleSource]

# Create a small sample dataset (like you'd get from a CSV file)
data = {
    'title': [
        'The Shawshank Redemption', 'The Godfather', 'Dark Knight', 
        'Pulp Fiction', 'Forrest Gump', 'Inception', 'Titanic',
        'Avengers: Endgame', 'Parasite', 'La La Land'
    ],
    'year': [1994, 1972, 2008, 1994, 1994, 2010, 1997, 2019, 2019, 2016],
    'rating': [9.3, 9.2, 9.0, 8.9, 8.8, 8.8, 7.8, 8.4, 8.6, 8.0]
}

# Load into a pandas DataFrame
movies = pd.DataFrame(data)

# Show top 5 highest-rated movies
print("Top 5 Highest-Rated Movies:")
print(movies.nlargest(5, 'rating')[['title', 'year', 'rating']])

# Plot average rating by decade
movies['decade'] = (movies['year'] // 10) * 10  # e.g., 1994 → 1990
avg_by_decade = movies.groupby('decade')['rating'].mean()

plt.figure(figsize=(8, 5))
plt.bar(avg_by_decade.index, avg_by_decade.values, width=8, color='skyblue')
plt.title("Average Movie Rating by Decade")
plt.xlabel("Decade")
plt.ylabel("Average Rating")
plt.xticks(avg_by_decade.index)
plt.ylim(7, 9.5)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()