# 🎬 Movie Recommendation System

A comprehensive Python-based Movie Recommendation System that suggests movies based on user preferences, genres, and customizable parameters. This project demonstrates fundamental Python data structures (lists and dictionaries) for managing a movie collection efficiently.

## 📋 Table of Contents
- [Features](#features)
- [Problem Statement](#problem-statement)
- [Project Objectives](#project-objectives)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Example User Flow](#example-user-flow)
- [Technologies Used](#technologies-used)
- [Author](#author)

## ✨ Features

✅ **Genre-Based Movie Recommendations** - Suggest movies based on user-selected genre  
✅ **Customizable Number of Recommendations** - Users can choose how many movie suggestions they receive  
✅ **Randomized Suggestions** - Ensures variety by picking random movies from the stored collection  
✅ **Add New Movies** - Users can expand the movie list by adding their own favorites  
✅ **Dictionary-Based Storage** - Store and update the movie collection in a Python dictionary  
✅ **Search Functionality** - Allow users to find a movie by title  
✅ **Interactive Menu System** - User-friendly interface with multiple options  

## 📌 Problem Statement

With thousands of movies released across various genres, users often struggle to find a movie that suits their preferences. This project creates a Movie Recommendation System that:

- Allows users to select a movie genre (Action, Comedy, Drama, Sci-Fi, Horror, etc.)
- Lets users decide how many recommendations they want
- Provides random movie recommendations from the selected genre
- Enables users to add new movies to the stored movie list
- Stores and retrieves the movie collection using dictionaries
- Allows users to search for a movie by title

## 🎯 Project Objectives

1. **Genre-Based Movie Recommendations** – Suggest movies based on user-selected genre
2. **Customizable Number of Recommendations** – Users can choose how many movie suggestions they receive
3. **Randomized Suggestions** – Ensure variety by picking random movies from the stored collection
4. **Add New Movies** – Users can expand the movie list by adding their own favorites
5. **Dictionary-Based Storage** – Store and update the movie collection in a Python dictionary
6. **Search Functionality** – Allow users to find a movie by title

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- Basic understanding of Python (lists, dictionaries, loops)

### Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/likhithc98-commits/Movie-Recommendation-System.git
cd Movie-Recommendation-System
```

2. No external dependencies required - uses only Python standard library!

## 📖 Usage

### Running the Application

```bash
python movie_recommendation_system.py
```

### Program Menu Options

When you run the program, you'll see the following menu:

```
========================================
🎬 MOVIE RECOMMENDATION SYSTEM 🎬
========================================
1. Get Movie Recommendations
2. Add a New Movie
3. Search for a Movie
4. View All Movies by Genre
5. Exit the Program
========================================
Select an option (1-5):
```

## 📁 Project Structure

```
Movie-Recommendation-System/
│
├── movie_recommendation_system.py  # Main application file
├── movies_database.py              # Movie database and initial data
├── recommendation_engine.py        # Core recommendation logic
├── README.md                       # Project documentation
└── requirements.txt               # Dependencies (if any)
```

## 🔄 How It Works

### 1. **Data Structure**
- Movies are stored in a dictionary where keys are genres and values are lists of movies
```python
movies_db = {
    'Action': ['Die Hard', 'Mission Impossible', ...],
    'Comedy': ['Superbad', 'The Hangover', ...],
    'Drama': ['The Shawshank Redemption', ...]
}
```

### 2. **Recommendation Engine**
- Uses Python's `random.sample()` to select unique movies
- Ensures no duplicate recommendations
- Handles edge cases (requesting more movies than available)

### 3. **Movie Management**
- Users can add new movies to existing genres
- New genres can be created on-the-fly
- All changes are reflected in the active session

### 4. **Search Functionality**
- Performs case-insensitive searches
- Returns genre and availability information
- Helpful error messages if movie not found

## 👥 Example User Flow

### Step-by-Step Example:

**Step 1:** User runs the program
```
Welcome to the Movie Recommendation System!
```

**Step 2:** User selects option 1 (Get Movie Recommendations)
```
Enter the genre (Action, Comedy, Drama, Sci-Fi, Horror, etc.): Comedy
```

**Step 3:** User specifies number of recommendations
```
How many movie recommendations do you want? 3
```

**Step 4:** System displays recommendations
```
🎬 Top 3 Comedy Movies for You:
1. Superbad
2. The Hangover
3. Juno
```

**Step 5:** User chooses to add a new movie (option 2)
```
Enter movie title: Tropic Thunder
Enter genre: Comedy
✓ 'Tropic Thunder' has been added to Comedy genre!
```

**Step 6:** User searches for a movie (option 3)
```
Enter movie title to search: Inception
✓ Found! 'Inception' is in the Sci-Fi genre.
```

## 💻 Technologies Used

- **Language:** Python 3.7+
- **Data Structures:** Dictionaries, Lists, Sets
- **Built-in Modules:** `random`, `sys`
- **Paradigm:** Object-Oriented Programming (OOP)

## 📊 Supported Genres

- Action
- Comedy
- Drama
- Sci-Fi
- Horror
- Romance
- Thriller
- Animation
- Documentary
- Fantasy

## 🎓 Learning Outcomes

After completing this project, you'll understand:

✓ How to work with Python dictionaries and lists  
✓ How to implement a recommendation algorithm  
✓ How to create interactive command-line applications  
✓ How to manage data structures efficiently  
✓ Best practices for user input validation  
✓ How to structure a Python project  

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Fork the repository
- Create a feature branch
- Add improvements or new features
- Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Your Name**  
Gradient Student | Digital Health | La Trobe University  
[LinkedIn](https://www.linkedin.com/in/your-profile/) | [GitHub](https://github.com/likhithc98-commits/)

---

**Happy Movie Watching! 🍿🎬**
