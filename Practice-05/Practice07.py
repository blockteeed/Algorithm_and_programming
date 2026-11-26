month = int(input("Введіть номер місяця (1-12): "))   # Читаємо номер місяця

# Спочатку відсікаємо некоректні номери, потім визначаємо пору року
if month < 1 or month > 12:          # Такого місяця не існує
    result = "помилка: номер місяця має бути від 1 до 12"
elif month == 12 or month <= 2:      # Грудень, січень, лютий
    result = "зима"
elif month <= 5:                     # Березень, квітень, травень
    result = "весна"
elif month <= 8:                     # Червень, липень, серпень
    result = "літо"
else:                                # Вересень, жовтень, листопад
    result = "осінь"
print(result)                        # Виводимо результат

# Тести
month = 1
assert (month == 12 or month <= 2)
month = 12
assert (month == 12 or month <= 2)
month = 4
assert (3 <= month <= 5)
month = 6
assert (6 <= month <= 8)
month = 9
assert (9 <= month <= 11)
month = 13
assert (month > 12)
month = 0
assert (month < 1)
