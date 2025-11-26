from pathlib import Path
import csv

path = Path('weather_data/samara_weather_07-2018.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Извлечение максимальных темпреатур.
highs = []
for row in reader:
    high = int(row[5])
    highs.append(high)

print(highs)