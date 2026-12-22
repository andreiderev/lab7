import csv
import numpy as np
import matplotlib.pyplot as plt

# ЗАВДАННЯ 1: Зчитування даних із CSV та програмне формування наборів даних
filename = 'life_expectancy_usa_ukr.csv'
data = {}
indicator_name = ""

with open(filename, mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        country = row['Country Name']
        year = int(row['Year'])
        value = float(row['Value'])
        indicator_name = row['Indicator Name']

        if country not in data:
            data[country] = {'years': [], 'values': []}

        data[country]['years'].append(year)
        data[country]['values'].append(value)

countries = list(data.keys())
years = np.array(data['Ukraine']['years'])
ukr_values = np.array(data['Ukraine']['values'])
usa_values = np.array(data['United States']['values'])

print("Доступні країни:", ", ".join(countries))
print(f"Показник: {indicator_name}")
print(f"Період спостережень: {years[0]}–{years[-1]}\n")


# ЗАВДАННЯ 2: Лінійний графік динаміки показника для України та США
plt.figure(figsize=(9, 5))
plt.plot(years, ukr_values, marker='o', label='Ukraine', color='#1f77b4', linewidth=2)
plt.plot(years, usa_values, marker='s', label='United States', color='#ff7f0e', linewidth=2)

plt.title(f'{indicator_name}\nDynamics for Ukraine and United States (2010–2019)', fontsize=13)
plt.xlabel('Year', fontsize=11)
plt.ylabel('Life expectancy (years)', fontsize=11)
plt.xticks(years)
plt.legend(title='Country')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()


# ЗАВДАННЯ 3: Стовпчаста діаграма для країни, яку вводить користувач
# Словник для зручного введення назви країни в будь-якому регістрі або скорочено
country_aliases = {
    'ukraine': 'Ukraine',
    'ukr': 'Ukraine',
    'україна': 'Ukraine',
    'united states': 'United States',
    'usa': 'United States',
    'сша': 'United States'
}

while True:
    user_input = input("Введіть назву країни для стовпчастої діаграми (Ukraine / United States): ").strip().lower()
    if user_input in country_aliases:
        selected_country = country_aliases[user_input]
        break
    print("Країну не знайдено. Спробуйте ввести 'Ukraine' або 'United States'.")

c_years = np.array(data[selected_country]['years'])
c_values = np.array(data[selected_country]['values'])
bar_color = '#1f77b4' if selected_country == 'Ukraine' else '#ff7f0e'

plt.figure(figsize=(9, 5))
bars = plt.bar(c_years, c_values, color=bar_color, width=0.6)

plt.title(f'{indicator_name} — {selected_country}', fontsize=13)
plt.xlabel('Year', fontsize=11)
plt.ylabel('Life expectancy (years)', fontsize=11)
plt.xticks(c_years)
plt.ylim(0, max(c_values) * 1.12)
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Підписи значень над стовпцями
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.8, f'{height:.2f}',
             ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.show()


 
# ЗАВДАННЯ 4: Кругова діаграма порівняння за 1 рік, заданий користувачем
available_years = data['Ukraine']['years']

while True:
    try:
        selected_year = int(input(f"Введіть рік для кругової діаграми ({available_years[0]}–{available_years[-1]}): "))
        if selected_year in available_years:
            break
        print(f"Дані доступні лише за роки: {available_years[0]}–{available_years[-1]}.")
    except ValueError:
        print("Будь ласка, введіть коректне ціле число (рік).")

idx_ukr = data['Ukraine']['years'].index(selected_year)
idx_usa = data['United States']['years'].index(selected_year)

pie_labels = ['Ukraine', 'United States']
pie_values = [data['Ukraine']['values'][idx_ukr], data['United States']['values'][idx_usa]]


def format_autopct(pct, allvals):
    absolute = pct / 100.0 * sum(allvals)
    return f'{pct:.1f}%\n({absolute:.2f} yrs)'


fig, ax = plt.subplots(figsize=(7, 5))
wedges, texts, autotexts = ax.pie(
    pie_values,
    labels=pie_labels,
    autopct=lambda pct: format_autopct(pct, pie_values),
    startangle=90,
    colors=['#1f77b4', '#ff7f0e'],
    textprops=dict(fontsize=10)
)

plt.setp(autotexts, size=10, weight='bold', color='white')
ax.set_title(f'{indicator_name}\nComparison for Ukraine and United States ({selected_year})', fontsize=12)
plt.tight_layout()
plt.show()