from pathlib import Path
from functions import fahrenheit_to_celsius as fc
import csv
from datetime import datetime

import matplotlib.pyplot as plt

path = Path('weather_data/death_walley_2018_simple.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Извлечение дат и максимальных темпреатур.
dates, highs, lows = [], [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    try:
        high = int(row[3])
        low = int(row[4])
    except ValueError:
        print(f"Недостающие данные для {current_date}")
    else:
        dates.append(current_date)
        highs.append(high)
        lows.append(low)

print(highs)

# Перевод в градусы °C
highs_c = [fc(high) for high in highs]
lows_c = [fc(low) for low in lows]

# Нанесение данных на диаграмму.
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, highs_c, color='red', alpha=0.5)
ax.plot(dates, lows_c, color='blue', alpha=0.5 )
ax.fill_between(dates, highs_c, lows_c, facecolor='blue', alpha=0.1)

# Форматирование диаграммы.
title = "Макс и мин температуры 'Долина Смерти', Калифорния, 2018"
ax.set_title(title, fontsize=20)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Температура (°C)",fontsize=16)
ax.tick_params(labelsize=16)

plt.show()