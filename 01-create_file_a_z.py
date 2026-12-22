import pandas as pd
import string
import openpyxl
import os

from collections import defaultdict


DATA_FOLDER = "data"
EXCEL_FILE = os.path.join(DATA_FOLDER, "filmes_az.xlsx")

os.makedirs(DATA_FOLDER, exist_ok=True)

# Asks the user for the path of the CSV file
def choose_csv_file():
    print("\n===============================")
    print("       MOVIE CSV IMPORT")
    print("===============================")

    while True:
            csv_path = input("Enter CSV file path: ").strip().strip('"')

            if not csv_path:
                print("Please enter a file path!")
                continue

            if not csv_path.lower().endswith(".csv"):
                csv_path += ".csv"

            if os.path.isfile(csv_path):
                return csv_path

            print("File not found! Please enter a valid path.")


# Reads the CSV file and groups movies by their starting letter
def import_movies_from_csv(csv_path):

    data_csv = pd.read_csv(csv_path, encoding="utf-8")

    movies_by_letter = defaultdict(list)

    for index, movie in data_csv.iterrows():
        movie_name = movie['Name']
        movie_year = movie['Year']

        start_letter = movie_name[0]
        if start_letter.islower():
            start_letter = movie_name[0].upper()
        if start_letter not in string.ascii_uppercase and start_letter not in string.digits:
            start_letter = movie_name[1].upper()
            
        movies_by_letter[start_letter].append([movie_name, movie_year])
    return movies_by_letter


# Creates an Excel workbook
def create_excel_file(movies_by_letter):

    wb = openpyxl.Workbook()

    for letter_movie, info_movie in sorted(movies_by_letter.items()):
        ws = wb.create_sheet(title=letter_movie)

        # Add column headers
        ws.append(['Name', 'Year'])

        for movie in info_movie:
            ws.append(movie)


    del wb['Sheet']     # Remove the default sheet

    # Save the workbook
    wb.save("filmes_az.xlsx")

    print("\nExcel file created successfully!")
    print(f"Saved to: {EXCEL_FILE}")



def main():
    csv_path = choose_csv_file()
    movies_by_letter = import_movies_from_csv(csv_path)
    create_excel_file(movies_by_letter)


if __name__ == "__main__":
    main()