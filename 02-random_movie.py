import pandas as pd
import string
import random

import os
from datetime import datetime


DATA_FOLDER = "data"
EXPORT_FOLDER = "exports"
GAME_CSV = os.path.join(DATA_FOLDER, "game.csv")
MOVIES_EXCEL = os.path.join(DATA_FOLDER, "filmes_az.xlsx")

os.makedirs(DATA_FOLDER, exist_ok=True)
os.makedirs(EXPORT_FOLDER, exist_ok=True)

a_z_count = {}

# Creates a dictionary containing all alphabet letters and their available quantities
def create_az_list(list, number):
    for letter in string.ascii_uppercase:
        list[letter] = number
    return list

# Calculates the remaining number of available letters for a saved game
def get_az_list_from_csv(df, id_game, number_each_letter):
    az_list = create_az_list({}, number_each_letter)
    game_data = df[df["Game_ID"] == id_game]

    for letter in game_data["Letter"]:
        if letter in az_list and az_list[letter] > 0:
            az_list[letter] -= 1

    return az_list

		


# Saves a game round and its results in the game CSV file
def save_game_result(game_id, round_number, letter, letter_player, movie, movie_player, number_each_letter):
    new_result = pd.DataFrame([{
        "Game_ID": game_id,
        "Round": round_number,
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Letter": letter,
        "Letter_Player": letter_player,
        "Movie": movie if movie is not None else "No movie available",
        "Movie_Player": movie_player,
        "number_each_letter": number_each_letter
    }])

    new_result.to_csv(GAME_CSV, mode="a", header=not os.path.exists(GAME_CSV) or os.path.getsize(GAME_CSV) == 0, index=False)

# Generates the next available game ID based on previously saved games
def get_next_game_id():

    if not os.path.exists(GAME_CSV) or os.path.getsize(GAME_CSV) == 0:
        return 1

    df = pd.read_csv(GAME_CSV)

    if df.empty:
        return 1

    return int(df["Game_ID"].max()) + 1


# Randomly selects an available letter and updates its remaining quantity
def choice_random_letter():
    available_letters = [letter for letter, count in a_z_count.items() if int(count) > 0]

    if not available_letters:
        print("No more letters available!")
        return None

    letter_choice = random.choice(available_letters)
    a_z_count[letter_choice] = int(a_z_count[letter_choice]) - 1
    return letter_choice


# Randomly selects a movie from the corresponding Excel sheet
def choice_random_movie(letter):
    excel_file = pd.ExcelFile(MOVIES_EXCEL)

    if letter not in excel_file.sheet_names:
        #print(f"No movie found for letter {letter}!")
        return None
    
    df_movies = pd.read_excel(MOVIES_EXCEL, sheet_name=letter)

    if df_movies.empty:
        #print(f"No movies available for letter {letter}!")
        return None

    movie_choice = random.choice(df_movies["Name"].tolist())

    df_movies = df_movies[df_movies["Name"] != movie_choice]

    with pd.ExcelWriter(MOVIES_EXCEL, engine="openpyxl", mode="a", if_sheet_exists="replace") as writer:
        df_movies.to_excel(writer, sheet_name=letter, index=False)

    return movie_choice





# Displays the available letters and allows the player to choose one
def your_choice_letter():
    available_letters = [letter for letter, count in a_z_count.items() if int(count) > 0]

    if not available_letters:
        print("No more letters available!")
        return None
    
    print("\n================================")
    print("       AVAILABLE LETTERS")
    print("================================")
    print(f"{'Letter':^15}{'Remaining':^15}")
    print("--------------------------------")

    for letter in available_letters:
        print(f"{letter:^15}{a_z_count[letter]:^15}")

    print("--------------------------------")

    while True:
        letter_choice = input("Choose your Letter: ").upper()

        if letter_choice in available_letters:
            a_z_count[letter_choice] -= 1
            return letter_choice

        print("Invalid option! This letter is unavailable.")


# Displays the available movies for a letter and allows the player to choose one
def your_choice_movie(letter):
    excel_file = pd.ExcelFile(MOVIES_EXCEL)

    if letter not in excel_file.sheet_names:
        #print(f"No movie found for letter {letter}!")
        return None
    
    df_movies = pd.read_excel(MOVIES_EXCEL, sheet_name=letter)

    if df_movies.empty:
        #print(f"No movies available for letter {letter}!")
        return None

    print("\n================================")
    print(f"Choose a movie starting with {letter}:")
    print("================================\n")

    for index, movie in df_movies.iterrows():
        print(f"({index+1}) {movie['Name']} ({movie['Year']})")

    while True:
        choice = input("\nChoose a movie: ").strip()

        if choice.isdigit() and 1 <= int(choice) <= len(df_movies):
            movie_choice = df_movies.iloc[int(choice) - 1]["Name"]
            break

        print("Invalid option! Please try again.")

    # Remove selected movie
    df_movies = df_movies[df_movies["Name"] != movie_choice]

    # Update Excel file
    with pd.ExcelWriter(MOVIES_EXCEL, engine="openpyxl", mode="a", if_sheet_exists="replace") as writer:
        df_movies.to_excel(writer, sheet_name=letter, index=False)

    return movie_choice




# Displays the main menu
def main_menu():
    while True:
        print("\n===== MOVIE CHALLENGE A-Z =====")
        print("(A) New Game")
        print("(B) Load Game")
        print("(C) Exit")

        choice = input("\nChoose an option: ").strip().upper()

        if choice == "A":
            id_game = get_next_game_id()

            result = system_choice()

            if result is None:
                continue

            game_mode, allorone, number_each_letter = result
            start_challenge(id_game, game_mode, allorone, number_each_letter)


        elif choice == "B":
            if not os.path.exists(GAME_CSV) or os.path.getsize(GAME_CSV) == 0:
                print("No saved games available!")
                continue


            df = pd.read_csv(GAME_CSV)
            df["Date"] = pd.to_datetime(df["Date"])

            games = df.groupby("Game_ID")["Date"].min()

            print("\n" + "=" * 55)
            print("                 SAVED GAMES")
            print("=" * 55)
            print(f"{'GAME ID':<15}{'DATE CREATED':<30}")
            print("-" * 55)

            for game_id, date in games.items():
                print(f"{game_id:<15}{date.strftime('%d/%m/%Y %H:%M'):<30}")

            print("=" * 55)

            while True:
                id_game = input("\nChoose your Load Game (0 to go back): ").strip()

                if id_game == "0":
                    break

                if id_game.isdigit() and int(id_game) in games.index:
                    id_game = int(id_game)
                    break

                print("Invalid Game ID! Please try again.")

            if id_game == "0":
                continue

            game_data = df[df["Game_ID"] == id_game]
            number_each_letter = int(game_data["number_each_letter"].iloc[0])
            a_z_count = get_az_list_from_csv(df, id_game, number_each_letter)
            second_main_menu(id_game, number_each_letter)


        elif choice == "C":
            print("Thanks for playing!")
            break

        else:
            print("Invalid option! Please try again.")



# Displays the saved game menu and allows the player to view, continue or export results
def second_main_menu(id_game, number_each_letter):
    while True:
        df = pd.read_csv(GAME_CSV)
        a_z_count = get_az_list_from_csv(df, id_game, number_each_letter)

        available_letters = sum(a_z_count.values())
    
        print("\n===== MOVIE CHALLENGE A-Z =====")
        print("(A) View")

        if available_letters > 0:
            print("(B) Add letter/s")
        else:
            print("All letters have been completed!")

        print("(C) Export results")
        print("(0) Back")

        

        choice = input("\nChoose an option: ").strip().upper()

        if choice == "A":
            show_table_results(id_game)

        elif choice == "B" and available_letters > 0:
            result = system_choice(load_game=True, number_each_letter=number_each_letter)

            if result is None:
                continue

            game_mode, allorone, _ = result
            start_challenge(id_game, game_mode, allorone, number_each_letter, load_game=True)

        elif choice == "C":
            export_game_results(id_game)

        elif choice == "0":
            return None
        
        else:
            print("Invalid option! Please try again.")

        

# Exports the selected game's results to a text file
def export_game_results(id_game):

    df = pd.read_csv(GAME_CSV)
    game_results = df[df["Game_ID"] == id_game]

    if game_results.empty:
        print("No results available to export!")
        return

    print("\n===============================")
    print("         EXPORT RESULTS")
    print("===============================")

    filename = input("Enter file name: ").strip()

    if not filename:
        print("Invalid file name!")
        return

    if not filename.lower().endswith(".txt"):
        filename += ".txt"

    table = game_results[["Round", "Letter", "Movie"]].copy()
    table["Movie"] = table["Movie"].fillna("No movie available!")

    content = (
        f"MOVIE CHALLENGE A-Z\n"
        f"GAME ID: {id_game}\n"
        f"{'=' * 65}\n\n"
        f"{'ROUND':<10}{'LETTER':<15}{'MOVIE':<40}\n"
        f"{'-' * 65}\n"
    )

    for _, row in table.iterrows():
        content += (
            f"{row['Round']:<10}"
            f"{row['Letter']:<15}"
            f"{row['Movie']:<40}\n"
        )

    content += "-" * 65

    file_path = os.path.join(EXPORT_FOLDER, filename)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

    print(f"\nResults exported successfully to {filename}!")

    if os.name == "nt":
        os.startfile(file_path)




# Asks the player to choose the game mode, number of letters and quantity per letter
def system_choice(load_game=False, number_each_letter=None):

    # GAME MODE
    while True:
        print("\n===============================")
        print("How do you want to play?")
        print("===============================")
        print("(A) Computer chooses the letter and the movie")
        print("(B) You choose the letter and the movie")
        print("(C) Computer chooses the letter, you choose the movie")
        print("(D) You choose the letter, computer chooses the movie")
        print("(0) Back")

        choice = input("Choose your game mode: ").strip().upper()

        if choice == "0":
            return None

        if choice in ["A", "B", "C", "D"]:
            break

        print("Invalid option! Please try again.")


    # ALL OR ONE
    while True:
        print("\n===============================")
        print("Do you want to play all letters or just one?")
        print("===============================")
        print("(A) All letters")
        print("(B) Just one letter")
        print("(0) Back")

        allorone = input("Choose your option: ").strip().upper()

        if allorone == "0":
            return system_choice(load_game, number_each_letter)

        if allorone in ["A", "B"]:
            break

        print("Invalid option! Please try again.")


    # NUMBER OF TIMES PER LETTER
    if not load_game:
        while True:
            print("\n===============================")
            print("How many times do you want each letter?")
            print("===============================")
            print("(0) Back")

            number_each_letter = input("Choose your Number: ").strip()

            if number_each_letter == "0":
                return system_choice(load_game, number_each_letter)

            if number_each_letter.isdigit() and int(number_each_letter) > 0:
                number_each_letter = int(number_each_letter)
                break

            print("Please enter a valid positive number!")

    
    return choice, allorone, number_each_letter





# Runs the game rounds according to the selected game mode
def start_challenge(id_game, game_mode, allorone, number_each_letter, load_game=False):
    global a_z_count

    if not load_game:
        a_z_count = create_az_list({}, number_each_letter)
        next_round = 1
    else:
        df = pd.read_csv(GAME_CSV)
        game_data = df[df["Game_ID"] == id_game]

        next_round = int(game_data["Round"].max()) + 1
        a_z_count = get_az_list_from_csv(df, id_game, number_each_letter)



    # Who chooses the letter?
    match game_mode:
        case "A" | "C":             #Computer chooses letter
            letter_function = choice_random_letter
            letter_player = "the computer"

        case "B" | "D":             #You chooses letter
            letter_function = your_choice_letter
            letter_player = "you"


    # Who chooses the movie?
    match game_mode:
        case "A" | "D":             #Computer chooses movie
            movie_function = choice_random_movie
            movie_player = "the computer"

        case "B" | "C":             #You chooses a movie
            movie_function = your_choice_movie
            movie_player = "you"

    total_available = sum(a_z_count.values())

    if total_available == 0:
        print("All letters have been completed!")
        return

    # Number of rounds
    if allorone == "A":
        total_rounds = total_available
    else:
        total_rounds = 1

    for round in range(total_rounds):
        letter_choice = letter_function()

        if letter_choice is None:
            print("No more letters available!")
            break

        movie_choice = movie_function(letter_choice)

        save_game_result(id_game, next_round, letter_choice, letter_player, movie_choice, movie_player, number_each_letter)

        print("\n========================================")
        print(f"ROUND {next_round}")
        print("========================================")

        print(f"Letter: {letter_choice}")
        print(f"Chosen by: {letter_player}")

        if movie_choice is None:
            print("Movie: No movie available!")
        else:
            print(f"Movie: {movie_choice}")
            print(f"Chosen by: {movie_player}")

        print("========================================")

        next_round += 1

    show_table_results(id_game)


# Displays all saved rounds of a selected game in a formatted table
def show_table_results(id_game):
        df = pd.read_csv(GAME_CSV)
        game_results = df[df["Game_ID"] == id_game]

        print("\n" + "=" * 65)
        print("                  MOVIE CHALLENGE A-Z")
        print("=" * 65)

        print(f"{'ROUND':<10}{'LETTER':<15}{'MOVIE':<40}")
        print("-" * 65)

        for _, row in game_results.iterrows():
            movie = row["Movie"]

            if pd.isna(movie):
                movie = "No movie available!"

            print(f"{row['Round']:<10}{row['Letter']:<15}{movie:<40}")

        print("-" * 65)


if __name__ == "__main__":
    main_menu()