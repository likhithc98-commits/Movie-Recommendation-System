"""
Recommendation Engine Module
Core logic for generating movie recommendations
"""

import random
from movies_database import MOVIES_DB, get_movies_by_genre, add_movie_to_genre

class RecommendationEngine:
    """
    Handles all recommendation operations for the Movie Recommendation System.
    """
    
    def __init__(self, movies_db):
        """
        Initialize the recommendation engine with a movie database.
        
        Args:
            movies_db (dict): Dictionary containing genres and their movies
        """
        self.movies_db = movies_db
    
    def get_recommendations(self, genre, num_recommendations):
        """
        Get random movie recommendations for a specific genre.
        
        Args:
            genre (str): The movie genre
            num_recommendations (int): Number of recommendations to generate
        
        Returns:
            list: List of recommended movies, or error message if invalid
        """
        # Check if genre exists
        if genre not in self.movies_db:
            return None
        
        movies = self.movies_db[genre]
        
        # Handle case where requested recommendations exceed available movies
        if num_recommendations > len(movies):
            num_recommendations = len(movies)
        
        if num_recommendations <= 0:
            return []
        
        # Get random unique recommendations
        recommendations = random.sample(movies, num_recommendations)
        return recommendations
    
    def add_movie(self, genre, movie_title):
        """
        Add a new movie to a specific genre.
        
        Args:
            genre (str): The genre name
            movie_title (str): The movie title
        
        Returns:
            bool: True if successful, False if movie already exists
        """
        return add_movie_to_genre(genre, movie_title)
    
    def search_movie(self, movie_title):
        """
        Search for a movie in the database.
        
        Args:
            movie_title (str): The movie title to search for
        
        Returns:
            dict: Dictionary with genre if found, or None if not found
        """
        for genre, movies in self.movies_db.items():
            # Case-insensitive search
            for movie in movies:
                if movie.lower() == movie_title.lower():
                    return {'movie': movie, 'genre': genre}
        return None
    
    def get_all_genres(self):
        """
        Get all available genres.
        
        Returns:
            list: List of all genre names
        """
        return list(self.movies_db.keys())
    
    def get_movies_by_genre(self, genre):
        """
        Get all movies for a specific genre.
        
        Args:
            genre (str): The genre name
        
        Returns:
            list: List of movies in that genre
        """
        return self.movies_db.get(genre, [])
    
    def get_genre_count(self):
        """
        Get the total number of genres.
        
        Returns:
            int: Number of genres
        """
        return len(self.movies_db)
    
    def get_total_movies(self):
        """
        Get the total number of movies in the database.
        
        Returns:
            int: Total count of movies
        """
        total = sum(len(movies) for movies in self.movies_db.values())
        return total
    
    def get_movies_count_by_genre(self):
        """
        Get movie count for each genre.
        
        Returns:
            dict: Dictionary with genre names and their movie counts
        """
        return {genre: len(movies) for genre, movies in self.movies_db.items()}
