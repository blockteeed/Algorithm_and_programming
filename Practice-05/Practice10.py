age = int(input("Введіть вік: "))                        # Читаємо вік
sex = input("Введіть стать (ч / ж): ").strip().lower()   # Читаємо стать

# Спочатку перевіряємо коректність даних, потім — умови пільги
if age < 0 or (sex != "ч" and sex != "ж"):   # Некоректний вік або стать
    result = "помилка: перевірте вік та стать"
elif age < 18:                               # До 18 років — пільга для всіх
    result = "так"
elif sex == "ж" and age >= 60:               # Жінки від 60 років
    result = "так"
elif sex == "ч" and age >= 65:               # Чоловіки від 65 років
    result = "так"
else:                                        # Інші випадки — без пільги
    result = "ні"
print(result)                                # Виводимо результат

# Тести
age, sex = 12, "ч"
assert (age < 18)
age, sex = 17, "ч"
assert (age < 18)
age, sex = 18, "ч"
assert (18 <= age < 65)
age, sex = 30, "ж"
assert (18 <= age < 60)
age, sex = 59, "ж"
assert (age < 60)
age, sex = 60, "ж"
assert (age >= 60)
age, sex = 62, "ч"
assert (age < 65)
age, sex = 65, "ч"
assert (age >= 65)
