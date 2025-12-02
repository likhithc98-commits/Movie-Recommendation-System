"""
Movie Database Module
Contains the initial movie database with various genres and movies.
"""

# Movie Database Dictionary
# Structure: {genre: [list of movies]}
MOVIES_DB = {
    'Action': [
        'Die Hard',
        'Mission Impossible',
        'The Dark Knight',
        'John Wick',
        'Mad Max: Fury Road',
        'Fast & Furious 7',
        'Avengers: Endgame',
        'Top Gun: Maverick',
        'The Expendables',
        'Terminator 2'
    ],
    'Comedy': [
        'Superbad',
        'The Hangover',
        'Juno',
        'Step Brothers',
        'Tropic Thunder',
        'Wedding Crashers',
        'Dodgeball',
        'Old School',
        'Bridesmaids',
        'The Grand Budapest Hotel'
    ],
    'Drama': [
        'The Shawshank Redemption',
        'Forrest Gump',
        'The Godfather',
        'Pulp Fiction',
        'Inception',
        'Interstellar',
        'The Matrix',
        'Titanic',
        'The Pursuit of Happyness',
        'Fight Club'
    ],
    'Sci-Fi': [
        'Inception',
        'Interstellar',
        'The Matrix',
        'Avatar',
        'Blade Runner 2049',
        'The Fifth Element',
        'Dune',
        'Back to the Future',
        'E.T. the Extra-Terrestrial',
        'Tron: Legacy'
    ],
    'Horror': [
        'The Shining',
        'Hereditary',
        'Get Out',
        'A Quiet Place',
        'The Ring',
        'Poltergeist',
        'The Exorcist',
        'Sinister',
        'Insidious',
        'The Conjuring'
    ],
    'Romance': [
        'The Notebook',
        'Titanic',
        'La La Land',
        'Pride and Prejudice',
        'The Fault in Our Stars',
        'Eternal Sunshine of the Spotless Mind',
        'About Time',
        'When Harry Met Sally',
        'Breakfast at Tiffany\'s',
        'Roman Holiday'
    ],
    'Thriller': [
        'Se7en',
        'Psycho',
        'Silence of the Lambs',
        'Gone Girl',
        'The Sixth Sense',
        'Parasite',
        'Shutter Island',
        'Mystic River',
        'No Country for Old Men',
        'Zodiac'
    ],
    'Animation': [
        'Toy Story',
        'The Lion King',
        'Frozen',
        'Coco',
        'Inside Out',
        'Spirited Away',
        'Finding Nemo',
        'Aladdin',
        'Moana',
        'Spider-Man: Into the Spider-Verse'
    ],
    'Documentary': [
        'Planet Earth',
        'Our Planet',
        'Cosmos',
        'The Social Dilemma',
        'Free Solo',
        'Won\'t You Be My Neighbor?',
        'My Octopus Teacher',
        'The Last Dance',
        'Tiger King',
        'Fyre'
    ],
    'Fantasy': [
        'The Lord of the Rings',
        'Harry Potter and the Philosopher\'s Stone',
        'Game of Thrones',
        'The Chronicles of Narnia',
        'Percy Jackson',
        'The Hobbit',
        'Fantastic Beasts',
        'The Witch',
        'Pan\'s Labyrinth',
        'Stardust'
    ]
}

def get_genres():
    """
    Return list of all available genres.
    """
    return list(MOVIES_DB.keys())

def get_movies_by_genre(genre):
    """
    Get all movies for a specific genre.
    
    Args:
        genre (str): The genre name
    
    Returns:
        list: List of movies in that genre, or empty list if genre doesn't exist
    """
    return MOVIES_DB.get(genre, [])

def add_movie_to_genre(genre, movie_title):
    """
    Add a movie to a specific genre.
    
    Args:
        genre (str): The genre name
        movie_title (str): The movie title to add
    
    Returns:
        bool: True if movie was added, False if it already exists
    """
    if genre not in MOVIES_DB:
        MOVIES_DB[genre] = []
    
    if movie_title not in MOVIES_DB[genre]:
        MOVIES_DB[genre].append(movie_title)
        return True
    return False
