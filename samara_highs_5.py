from pathlib import Path
from functions import fahrenheit_to_celsius as fc
import csv
from datetime import datetime

import matplotlib.pyplot as plt

path = Path('weather_data/samara_weather_07-2018.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Извлечение дат и максимальных темпреатур.
dates, highs = [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    high = int(row[5])
    dates.append(current_date)
    highs.append(high)

print(highs)

# Перевод в градусы °C
highs_c = [fc(high) for high in highs]

# Нанесение данных на диаграмму.
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs_c, color='red')

# Форматирование диаграммы.
ax.set_title("Максимальные температыры Самара, Июль 2018", fontsize=24)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Температура (°C)",fontsize=16)
ax.tick_params(labelsize=16)

plt.show()