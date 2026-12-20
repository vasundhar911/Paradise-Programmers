import csv

file_path = "data/city_day.csv"

with open(file_path, "r", encoding="utf-8-sig") as file:
    reader = csv.reader(file)

    print("COLUMN NAMES:")
    print(next(reader))

    print("\nFIRST DATA ROW:")
    print(next(reader))