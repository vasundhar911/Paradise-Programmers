
import csv
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "results", "air_quality_features.csv"
)

OUTPUT_FILE = os.path.join(
    BASE_DIR, "results", "scaled_air_quality.csv"
)

columns = [
    "PM2.5", "PM10", "NO", "NO2", "NOx",
    "NH3", "CO", "SO2", "O3", "Benzene",
    "Toluene", "Xylene", "AQI"
]

with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))

# Calculate minimum and maximum values
min_max = {}

for col in columns:
    values = [
        float(row[col])
        for row in rows
        if row[col].strip()
    ]

    if values:
        min_max[col] = (min(values), max(values))

# Apply Min-Max Scaling
for row in rows:
    for col in columns:
        if row[col].strip() and col in min_max:
            minimum, maximum = min_max[col]

            if maximum != minimum:
                scaled = (
                    float(row[col]) - minimum
                ) / (maximum - minimum)
            else:
                scaled = 0.0

            row[col] = str(round(scaled, 6))

# Save scaled data
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Feature scaling completed!")
print("Scaling method: Min-Max Scaling")
print("Scaled range: 0 to 1")
print("Total records:", len(rows))
print("Saved file:", OUTPUT_FILE)
