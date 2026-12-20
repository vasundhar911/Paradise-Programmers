
import csv
import os
from datetime import datetime
import random

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "results", "air_quality_features.csv"
)

TRAIN_FILE = os.path.join(
    BASE_DIR, "results", "train_data.csv"
)

TEST_FILE = os.path.join(
    BASE_DIR, "results", "test_data.csv"
)

SCALED_TRAIN_FILE = os.path.join(
    BASE_DIR, "results", "scaled_train_data.csv"
)

SCALED_TEST_FILE = os.path.join(
    BASE_DIR, "results", "scaled_test_data.csv"
)

numeric_columns = [
    "PM2.5", "PM10", "NO", "NO2", "NOx",
    "NH3", "CO", "SO2", "O3", "Benzene",
    "Toluene", "Xylene", "AQI"
]

# Read data
with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    rows = list(reader)
    fieldnames = reader.fieldnames

# Sort by date
rows.sort(
    key=lambda row: datetime.strptime(row["Date"], "%Y-%m-%d")
)

# Split chronologically
split_index = int(len(rows) * 0.8)

train_rows = rows[:split_index]
test_rows = rows[split_index:]

# Save original train and test datasets
def save_csv(path, data):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

save_csv(TRAIN_FILE, train_rows)
save_csv(TEST_FILE, test_rows)

# Calculate scaling parameters ONLY from training data
scaling_parameters = {}

for col in numeric_columns:
    values = [
        float(row[col])
        for row in train_rows
        if row[col].strip()
    ]

    if values:
        scaling_parameters[col] = (min(values), max(values))

# Apply training-based scaling to both datasets
def scale_data(data):
    scaled_rows = []

    for original in data:
        row = original.copy()

        for col, (minimum, maximum) in scaling_parameters.items():
            if row[col].strip():
                value = float(row[col])

                if maximum != minimum:
                    value = (value - minimum) / (maximum - minimum)
                else:
                    value = 0.0

                row[col] = str(round(value, 6))

        scaled_rows.append(row)

    return scaled_rows

scaled_train = scale_data(train_rows)
scaled_test = scale_data(test_rows)

save_csv(SCALED_TRAIN_FILE, scaled_train)
save_csv(SCALED_TEST_FILE, scaled_test)

print("Chronological Train-Test Split Completed!")
print("Training records:", len(train_rows))
print("Testing records:", len(test_rows))
print("Training date range:", train_rows[0]["Date"], "to", train_rows[-1]["Date"])
print("Testing date range:", test_rows[0]["Date"], "to", test_rows[-1]["Date"])
print("Scaling fitted using training data only.")
print("All files saved in results folder.")
