
import csv
import os
from collections import defaultdict
from datetime import datetime
from statistics import median

# Project folders
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_FILE = os.path.join(BASE_DIR, "data", "city_day.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "results", "clean_city_day.csv")
REPORT_FILE = os.path.join(BASE_DIR, "results", "missing_report.txt")

numeric_columns = [
    "PM2.5", "PM10", "NO", "NO2", "NOx",
    "NH3", "CO", "SO2", "O3", "Benzene",
    "Toluene", "Xylene", "AQI"
]

# Read dataset
with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)
    fieldnames = reader.fieldnames

print("Original rows:", len(rows))

# Count missing values
missing_counts = {
    col: sum(1 for row in rows if not row[col].strip())
    for col in fieldnames
}

# Remove duplicate records
unique_rows = []
seen = set()

for row in rows:
    key = (row["City"], row["Date"])
    if key not in seen:
        seen.add(key)
        unique_rows.append(row)

print("Duplicate rows removed:", len(rows) - len(unique_rows))

# Convert valid numeric values
for row in unique_rows:
    for col in numeric_columns:
        try:
            value = float(row[col])
            if value < 0:
                row[col] = ""
            else:
                row[col] = str(value)
        except (ValueError, TypeError):
            row[col] = ""

# Calculate city-wise medians
city_medians = defaultdict(dict)

for city in set(row["City"] for row in unique_rows):
    city_rows = [row for row in unique_rows if row["City"] == city]

    for col in numeric_columns:
        values = [
            float(row[col])
            for row in city_rows
            if row[col] != ""
        ]

        if values:
            city_medians[city][col] = median(values)

# Fill missing values using city-wise median
for row in unique_rows:
    city = row["City"]

    for col in numeric_columns:
        if row[col] == "" and col in city_medians[city]:
            row[col] = str(city_medians[city][col])

# Save cleaned dataset
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(unique_rows)

# Save missing values report
with open(REPORT_FILE, "w", encoding="utf-8") as file:
    file.write("AIR QUALITY DATA MISSING VALUE REPORT\n")
    file.write("=" * 40 + "\n")

    for col, count in missing_counts.items():
        file.write(f"{col}: {count}\n")

print("\nPreprocessing completed!")
print("Cleaned dataset:", OUTPUT_FILE)
print("Missing report:", REPORT_FILE)
print("Final rows:", len(unique_rows))
