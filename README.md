# Movie-Challenge-A-Z

## About the Project
I enjoy watching movies, so I decided to create a personal movie-related challenge.

The idea is simple: watch movies from A to Z, meaning watching movies whose titles start with each of the 26 letters of the alphabet.

The goal is to complete the alphabet from A to Z by watching at least one movie for each letter.

## Challenge Rules
- Each letter of the alphabet has a usage counter.
- At the beginning of the game, you can define how many times each letter can be drawn.
- Every time a letter is drawn, its counter decreases by one.
- When the counter reaches zero, that letter is no longer available for future draws.
- The goal is not to watch the number of movies defined by the counter for each letter, but to watch at least one movie for every letter.
- Letters can be drawn multiple times, even if you have already watched a movie starting with that letter.

### Where Is the Challenge?
Imagine you set the usage limit to 3 times per letter.

The computer could draw the letter A three times before removing it from the draw pool. Meanwhile, you may have already watched a movie starting with A, but none of the other letters may have been drawn yet.

That's why you never know how many movies you'll need to watch before completing the challenge!

It could take just 26 movies or many more.

## Game Modes
- You can choose between four different game modes:
- The computer chooses both the letter and the movie.
- You choose both the letter and the movie.
- The computer chooses the letter, and you choose the movie.
- You choose the letter, and the computer chooses the movie.

You can also choose to play all available letters at once or just one letter at a time.

## Development
This project was developed in Python purely for fun and as a way to practise programming (vibe coding).

It is not a professional project, and the code may not always follow the best programming practices or software architecture principles.

The main goal was to learn, experiment, solve problems and, above all, create something I could use for my own challenge.

Initially, `02-random_movie.py` was created simply to randomly select a letter and a movie. However, during development, new ideas came up, and I decided to add more features, such as different game modes, creating and loading games, managing available letters, saving results and exporting tables.

As a result, the project ended up becoming more complete than originally planned.

## Project Structure
`01-create_file_a_z.py`
- The movies used in this project were obtained from my personal Letterboxd watchlist.
- Letterboxd allows you to export your watchlist as a CSV file (for example, watchlist-rafaelr.csv).
- This first script reads the CSV file, organizes the movies according to the first letter of their titles and creates an Excel file (filmes_az.xlsx).
- The Excel file is organized into separate sheets, one for each letter, containing the movie title and release year.
- This creates an organized movie database that will later be used by the game.

`02-random_movie.py`

This is the main script of the project, containing the core functionality of Movie Challenge A-Z.

It is responsible for:
- Creating and managing new games.
- Loading previously saved games.
- Managing available letters and their remaining usage counts.
- Supporting different game modes.
- Selecting movies manually or randomly.
- Preventing movie repetitions by updating the Excel database.
- Saving game results and progress to a CSV file.
- Exporting the final results table to a text file.
  
## File Organization
- `data/` - Contains the game's data files (game.csv and filmes_az.xlsx).
- `exports/` - Contains exported game results.
- `01-create_file_a_z.py` - Creates the movie database.
- `02-random_movie.py` - Main game script.

## Installation
1. Clone the repository
```
git clone https://github.com/RafaelRibeiro2003/Movie-Challenge-A-Z
```
2. Navigate to the project folder
```
cd Movie_Challenge_A_Z
```
3. Install the required libraries

Requirements: Python 3, pandas e openpyxl
```
pip install pandas openpyxl
```
4. Export your Letterboxd Watchlist
Export your personal Letterboxd watchlist as a CSV file.
<img src="images/Letterboxd_Watchlist.png" alt="Letterboxd Watchlist export"/>

5. Generate the movie database

Run the movie database generator:
```
python 01-create_file_a_z.py
```
When prompted, enter the path to your exported CSV file.

6. Run the game

Start the game by running:
```
python 02-random_movie.py
```
