# Movie Recommendation System

# Step 1: Store genres and movies in a nested list
movies = [
    ["Action", ["Mad Max", "John Wick", "Die Hard"]],
    ["Comedy", ["The Mask", "Superbad", "Step Brothers"]],
    ["Drama", ["The Shawshank Redemption", "Forrest Gump", "The Godfather"]],
]

while True:
    print("\n--- Movie Recommendation System ---")
    print("1. View All Movies")
    print("2. Search Movies by Genre")
    print("3. Add Movie to Genre")
    print("4. Remove Movie from Genre")
    print("5. Count Total Movies")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":  # Display all movies
        print("\n🎬 All Movies:")
        for genre, movie_list in movies:  # nested loop
            print(f"\n{genre}:")
            for movie in movie_list:
                print(f" - {movie}")

    elif choice == "2":  # Search by genre
        genre_name = input("Enter genre to search: ")
        found = False
        for genre, movie_list in movies:
            if genre.lower() == genre_name.lower():
                print(f"\n🎭 Movies in {genre}:")
                for movie in movie_list:
                    print(f" - {movie}")
                found = True
                break
        if not found:
            print("❌ Genre not found.")

    elif choice == "3":  # Add movie
        genre_name = input("Enter genre to add movie to: ")
        for genre, movie_list in movies:
            if genre.lower() == genre_name.lower():
                new_movie = input("Enter movie name: ")
                movie_list.append(new_movie)
                print(f"✅ '{new_movie}' added to {genre}.")
                break
        else:
            print("❌ Genre not found.")

    elif choice == "4":  # Remove movie
        genre_name = input("Enter genre to remove movie from: ")
        for genre, movie_list in movies:
            if genre.lower() == genre_name.lower():
                movie_to_remove = input("Enter movie name to remove: ")
                if movie_to_remove in movie_list:
                    movie_list.remove(movie_to_remove)
                    print(f"🗑 '{movie_to_remove}' removed from {genre}.")
                else:
                    print("❌ Movie not found.")
                break
        else:
            print("❌ Genre not found.")

    elif choice == "5":  # Count movies
        total_count = sum(len(movie_list) for _, movie_list in movies)
        print(f"📊 Total movies available: {total_count}")

    elif choice == "6":  # Exit
        print("👋 Exiting Movie Recommendation System.")
        break

    else:
        print("⚠ Invalid choice. Please select 1-6.")


