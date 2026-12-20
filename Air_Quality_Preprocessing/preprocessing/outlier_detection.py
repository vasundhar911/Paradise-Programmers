
import csv
import os
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "results", "clean_city_day.csv"
)

OUTPUT_FILE = os.path.join(
    BASE_DIR, "results", "outlier_report.csv"
)

columns = [
    "PM2.5", "PM10", "NO", "NO2", "NOx",
    "NH3", "CO", "SO2", "O3", "Benzene",
    "Toluene", "Xylene", "AQI"
]

def percentile(values, p):
    values = sorted(values)
    position = (len(values) - 1) * p
    lower = int(position)
    upper = min(lower + 1, len(values) - 1)

    fraction = position - lower

    return (
        values[lower] * (1 - fraction)
        + values[upper] * fraction
    )

# Read cleaned dataset
with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))

# Group rows city-wise
city_data = defaultdict(list)

for row in rows:
    city_data[row["City"]].append(row)

report = []

for city, city_rows in city_data.items():

    for col in columns:

        values = [
            float(row[col])
            for row in city_rows
            if row[col].strip()
        ]

        if len(values) < 4:
            continue

        q1 = percentile(values, 0.25)
        q3 = percentile(values, 0.75)

        iqr = q3 - q1

        lower_limit = q1 - 1.5 * iqr
        upper_limit = q3 + 1.5 * iqr

        outliers = [
            value for value in values
            if value < lower_limit or value > upper_limit
        ]

        report.append({
            "City": city,
            "Parameter": col,
            "Total_Values": len(values),
            "Q1": round(q1, 2),
            "Q3": round(q3, 2),
            "Lower_Limit": round(lower_limit, 2),
            "Upper_Limit": round(upper_limit, 2),
            "Outlier_Count": len(outliers)
        })

# Save report
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

    fieldnames = [
        "City", "Parameter", "Total_Values",
        "Q1", "Q3", "Lower_Limit",
        "Upper_Limit", "Outlier_Count"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(report)

print("Outlier detection completed!")
print("Cities analyzed:", len(city_data))
print("Report saved:", OUTPUT_FILE)
print("Total city-parameter combinations:", len(report))
