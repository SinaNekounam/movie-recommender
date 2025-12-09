# Movie Recommender (Python CLI)

A simple command-line tool that loads movie data from a CSV file and allows the user to:

- View all movies
- Search movies by genre
- Search movies by release year
- Search movies by minimum rating
- Get top movie recommendations based on favourite genre

This project was built in pure Python using only basic built-in functions, lists, and dictionaries.  
It demonstrates practical data processing, searching, sorting, user input handling, and program design.

---

## Features

### ✔ Load Movies from CSV
Reads `movies.csv` and converts each row into a structured dictionary.

### ✔ Show All Movies
Prints each movie with title, year, genre, and rating.

### ✔ Search by Genre
Case-insensitive search (e.g., "sci-fi", "Sci-Fi", "SCI-FI").

### ✔ Search by Year
Finds movies released in a specific year.

### ✔ Search by Minimum Rating
Shows all movies above a chosen IMDb-like rating.

### ✔ Recommendations
Asks the user for a favourite genre, filters movies in that genre, sorts them by rating, and prints the top 3.

---

## Project Structure

