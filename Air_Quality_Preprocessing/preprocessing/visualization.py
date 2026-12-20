
import csv
import os
import matplotlib.pyplot as plt
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "results", "air_quality_features.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "results", "graphs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))

# 1. Average AQI by year
year_aqi = defaultdict(list)

for row in rows:
    if row["AQI"].strip():
        year_aqi[row["Year"]].append(float(row["AQI"]))

years = sorted(year_aqi.keys())
avg_aqi = [
    sum(year_aqi[y]) / len(year_aqi[y])
    for y in years
]

plt.figure(figsize=(10, 5))
plt.plot(years, avg_aqi, marker="o")
plt.title("Average AQI by Year")
plt.xlabel("Year")
plt.ylabel("Average AQI")
plt.grid(True)
plt.savefig(os.path.join(OUTPUT_DIR, "yearly_aqi.png"))
plt.close()

# 2. Average PM2.5 by season
season_pm = defaultdict(list)

for row in rows:
    if row["PM2.5"].strip():
        season_pm[row["Season"]].append(float(row["PM2.5"]))

seasons = ["Winter", "Summer", "Monsoon", "Post-Monsoon"]
values = [
    sum(season_pm[s]) / len(season_pm[s])
    if season_pm[s] else 0
    for s in seasons
]

plt.figure(figsize=(9, 5))
plt.bar(seasons, values)
plt.title("Average PM2.5 by Season")
plt.xlabel("Season")
plt.ylabel("Average PM2.5")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "seasonal_pm25.png"))
plt.close()

# 3. AQI distribution
aqi_values = [
    float(row["AQI"])
    for row in rows
    if row["AQI"].strip()
]

plt.figure(figsize=(9, 5))
plt.hist(aqi_values, bins=30, edgecolor="black")
plt.title("AQI Distribution")
plt.xlabel("AQI")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "aqi_distribution.png"))
plt.close()

print("Visualization completed!")
print("Graphs saved in:", OUTPUT_DIR)
