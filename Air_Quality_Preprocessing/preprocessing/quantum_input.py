
import csv
import os
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "results", "clean_city_day.csv"
)

OUTPUT_FILE = os.path.join(
    BASE_DIR, "results", "quantum_input.csv"
)

pollutants = [
    "PM2.5", "PM10", "SO2",
    "NO2", "CO", "O3"
]

city_data = defaultdict(lambda: defaultdict(list))

with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        city = row["City"]

        for pollutant in pollutants:
            value = row[pollutant].strip()

            if value:
                city_data[city][pollutant].append(float(value))

# Calculate city-wise averages
output_rows = []

for city, measurements in city_data.items():

    result = {"City": city}

    for pollutant in pollutants:
        values = measurements[pollutant]

        if values:
            result[pollutant] = round(
                sum(values) / len(values), 3
            )
        else:
            result[pollutant] = ""

    output_rows.append(result)

# Save quantum input dataset
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

    fieldnames = ["City"] + pollutants

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(output_rows)

print("Quantum input preparation completed!")
print("Total cities:", len(output_rows))
print("Pollutants:", pollutants)
print("Saved file:", OUTPUT_FILE)
