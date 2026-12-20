
import csv
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "results", "clean_city_day.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "results", "air_quality_features.csv")

def get_season(month):
    if month in [3, 4, 5]:
        return "Summer"
    elif month in [6, 7, 8, 9]:
        return "Monsoon"
    elif month in [10, 11]:
        return "Post-Monsoon"
    else:
        return "Winter"

with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))

for row in rows:
    date = datetime.strptime(row["Date"], "%Y-%m-%d")

    row["Year"] = date.year
    row["Month"] = date.month
    row["Day"] = date.day
    row["Season"] = get_season(date.month)
    row["DayOfWeek"] = date.strftime("%A")

new_columns = list(rows[0].keys())

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=new_columns)
    writer.writeheader()
    writer.writerows(rows)

print("Feature engineering completed!")
print("Total records:", len(rows))
print("New features: Year, Month, Day, Season, DayOfWeek")
print("Saved file:", OUTPUT_FILE)
