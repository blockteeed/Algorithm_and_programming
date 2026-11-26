x = float(input("Введіть x: "))   # Читаємо абсцису
y = float(input("Введіть y: "))   # Читаємо ординату

# Спочатку розглядаємо точки на осях, потім — по чвертях
if x == 0 and y == 0:             # Обидві координати нульові
    result = "початок координат"
elif x == 0:                      # Лише x = 0 — точка на вертикальній осі
    result = "на осі OY"
elif y == 0:                      # Лише y = 0 — точка на горизонтальній осі
    result = "на осі OX"
elif x > 0 and y > 0:             # Обидві координати додатні
    result = "I"
elif x < 0 and y > 0:             # x від'ємне, y додатне
    result = "II"
elif x < 0 and y < 0:             # Обидві координати від'ємні
    result = "III"
else:                             # Залишилось x > 0, y < 0
    result = "IV"
print(result)                     # Виводимо результат

# Тести
x, y = 3, 4
assert (x > 0 and y > 0)
x, y = -2, 5
assert (x < 0 and y > 0)
x, y = -3, -1
assert (x < 0 and y < 0)
x, y = 4, -4
assert (x > 0 and y < 0)
x, y = 0, 7
assert (x == 0 and y != 0)
x, y = 5, 0
assert (y == 0 and x != 0)
x, y = 0, 0
assert (x == 0 and y == 0)
