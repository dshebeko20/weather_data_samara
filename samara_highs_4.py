from pathlib import Path
from functions import fahrenheit_to_celsius as fc
import csv

import matplotlib.pyplot as plt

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

# Перевод в градусы °C
highs_c = [fc(high) for high in highs]

# Нанесение данных на диаграмму.
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(highs_c, color='red')

# Форматирование диаграммы.
ax.set_title("Максимальные температыры Самара, Июль 2018", fontsize=24)
ax.set_xlabel('', fontsize=16)
ax.set_ylabel("Температура (°C)",fontsize=16)
ax.tick_params(labelsize=16)

plt.show()