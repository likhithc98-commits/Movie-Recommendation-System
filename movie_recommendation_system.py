"""
Movie Recommendation System - Main Application
A complete Python-based system for movie recommendations

Author: Your Name
Date: 2024
"""

from movies_database import MOVIES_DB
from recommendation_engine import RecommendationEngine

def print_header():
    """Print the application header."""
    print("\n" + "="*50)
    print("🎬 MOVIE RECOMMENDATION SYSTEM 🎬")
    print("="*50 + "\n")

def print_menu():
    """Display the main menu options."""
    print("\nSelect an option:")
    print("1. Get Movie Recommendations")
    print("2. Add a New Movie")
    print("3. Search for a Movie")
    print("4. View All Movies by Genre")
    print("5. View Database Statistics")
    print("6. Exit the Program")
    print("-" * 50)

def get_recommendations(engine):
    """Handle movie recommendation request."""
    print("\n" + "="*50)
    print("🎬 GET MOVIE RECOMMENDATIONS 🎬")
    print("="*50)
    
    genres = engine.get_all_genres()
    print("\nAvailable Genres:")
    for i, genre in enumerate(genres, 1):
        count = len(engine.get_movies_by_genre(genre))
        print(f"  {i}. {genre} ({count} movies)")
    
    try:
        genre_choice = input("\nEnter genre name: ").strip()
        num_rec = int(input("How many recommendations do you want? "))
        
        if num_rec <= 0:
            print("\n❌ Please enter a positive number!")
            return
        
        recommendations = engine.get_recommendations(genre_choice, num_rec)
        
        if recommendations is None:
            print(f"\n❌ Genre '{genre_choice}' not found!")
            return
        
        if not recommendations:
            print(f"\n❌ No movies available in '{genre_choice}' genre.")
            return
        
        print(f"\n✅ Top {len(recommendations)} {genre_choice} Movies for You:")
        for i, movie in enumerate(recommendations, 1):
            print(f"  {i}. {movie}")
    
    except ValueError:
        print("\n❌ Invalid input! Please enter valid values.")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

def add_movie(engine):
    """Handle adding a new movie."""
    print("\n" + "="*50)
    print("➕ ADD A NEW MOVIE ➕")
    print("="*50)
    
    try:
        movie_title = input("\nEnter movie title: ").strip()
        genre = input("Enter genre: ").strip()
        
        if not movie_title or not genre:
            print("\n❌ Movie title and genre cannot be empty!")
            return
        
        success = engine.add_movie(genre, movie_title)
        
        if success:
            print(f"\n✅ '{movie_title}' has been added to {genre} genre!")
        else:
            print(f"\n⚠️ '{movie_title}' already exists in {genre} genre.")
    
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

def search_movie(engine):
    """Handle movie search."""
    print("\n" + "="*50)
    print("🔍 SEARCH FOR A MOVIE 🔍")
    print("="*50)
    
    try:
        movie_title = input("\nEnter movie title to search: ").strip()
        
        if not movie_title:
            print("\n❌ Movie title cannot be empty!")
            return
        
        result = engine.search_movie(movie_title)
        
        if result:
            print(f"\n✅ Found! '{result['movie']}' is in the {result['genre']} genre.")
        else:
            print(f"\n❌ Movie '{movie_title}' not found in the database.")
    
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

def view_all_movies(engine):
    """Display all movies organized by genre."""
    print("\n" + "="*50)
    print("📚 ALL MOVIES BY GENRE 📚")
    print("="*50)
    
    genres = engine.get_all_genres()
    
    for genre in genres:
        movies = engine.get_movies_by_genre(genre)
        print(f"\n{genre.upper()}:")
        for movie in movies:
            print(f"  • {movie}")

def show_statistics(engine):
    """Display database statistics."""
    print("\n" + "="*50)
    print("📊 DATABASE STATISTICS 📊")
    print("="*50)
    
    print(f"\nTotal Genres: {engine.get_genre_count()}")
    print(f"Total Movies: {engine.get_total_movies()}")
    
    print("\nMovies per Genre:")
    genre_counts = engine.get_movies_count_by_genre()
    for genre, count in sorted(genre_counts.items()):
        print(f"  {genre}: {count} movies")

def main():
    """Main application loop."""
    engine = RecommendationEngine(MOVIES_DB)
    
    print_header()
    print("Welcome to the Movie Recommendation System!")
    print("This system will help you find the perfect movie based on your preferences.")
    
    while True:
        print_menu()
        choice = input("Select an option (1-6): ").strip()
        
        if choice == '1':
            get_recommendations(engine)
        elif choice == '2':
            add_movie(engine)
        elif choice == '3':
            search_movie(engine)
        elif choice == '4':
            view_all_movies(engine)
        elif choice == '5':
            show_statistics(engine)
        elif choice == '6':
            print("\n" + "="*50)
            print("Thank you for using the Movie Recommendation System!")
            print("Happy Movie Watching! 🍿🎬")
            print("="*50 + "\n")
            break
        else:
            print("\n❌ Invalid choice! Please select option 1-6.")

if __name__ == "__main__":
    main()
