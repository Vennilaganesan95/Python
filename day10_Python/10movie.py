# Movie data: {movie_name: {"ratings": [...], "genre": ..., "avg_rating": float}}
movies = {
    "Inception": {"ratings": [5, 4, 5], "genre": "Sci-Fi", "avg_rating": 0.0},
    "Titanic": {"ratings": [4, 4, 3], "genre": "Romance", "avg_rating": 0.0},
    "Avengers": {"ratings": [5, 5, 5], "genre": "Action", "avg_rating": 0.0},
    "La La Land": {"ratings": [3, 4, 4], "genre": "Musical", "avg_rating": 0.0},
}

# Function to update average rating
def update_avg_rating(movie_name):
    ratings = movies[movie_name]["ratings"]
    movies[movie_name]["avg_rating"] = sum(ratings) / len(ratings)

# Initialize avg_rating for all movies
for movie in movies:
    update_avg_rating(movie)

# Add a new rating for a movie
def add_rating(movie_name, rating):
    if movie_name in movies:
        movies[movie_name]["ratings"].append(rating)
        update_avg_rating(movie_name)
        print(f"Added rating {rating} for '{movie_name}'. New average: {movies[movie_name]['avg_rating']:.2f}")
    else:
        print(f"Movie '{movie_name}' not found.")

# Sort movies by average rating (descending)
def sort_movies_by_rating():
    sorted_movies = sorted(movies.items(), key=lambda x: x[1]["avg_rating"], reverse=True)
    print("\nMovies sorted by average rating:")
    for movie, info in sorted_movies:
        print(f"{movie}: {info['avg_rating']:.2f} ({info['genre']})")

# Filter movies by genre using dictionary comprehension
def filter_by_genre(genre):
    filtered = {movie: info for movie, info in movies.items() if info["genre"].lower() == genre.lower()}
    print(f"\nMovies in genre '{genre}':")
    if filtered:
        for movie, info in filtered.items():
            print(f"{movie}: Avg Rating = {info['avg_rating']:.2f}")
    else:
        print("No movies found in this genre.")

# Example usage
add_rating("Inception", 4)
add_rating("Titanic", 5)
sort_movies_by_rating()
filter_by_genre("Action")
filter_by_genre("Drama")  # No movies in this genre
