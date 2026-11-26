n = int(input("Введіть ціле число: "))   # Читаємо число

# Визначаємо знак числа
if n > 0:                    # Більше за нуль
    result = "додатне"
elif n < 0:                  # Менше за нуль
    result = "від'ємне"
else:                        # Єдиний залишився випадок — нуль
    result = "нуль"
print(f"{n} — {result}")     # Виводимо результат

# Тести
x = 7
assert (x > 0)
x = -7
assert (x < 0)
x = 0
assert (x == 0)
x = -1
assert (x < 0)
x = 1
assert (x > 0)
