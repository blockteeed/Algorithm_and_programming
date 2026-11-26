a = float(input("Введіть першу сторону: "))   # Читаємо першу сторону
b = float(input("Введіть другу сторону: "))   # Читаємо другу сторону
c = float(input("Введіть третю сторону: "))   # Читаємо третю сторону

# Трикутник існує, якщо всі сторони додатні й виконується нерівність трикутника
exists = a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a

if not exists:                       # Складати трикутник не можна
    result = "не трикутник"
elif a == b == c:                    # Усі три сторони рівні
    result = "рівносторонній"
elif a == b or b == c or a == c:     # Рівні рівно дві сторони
    result = "рівнобедрений"
else:                                # Усі сторони різні
    result = "різносторонній"
print(result)                        # Виводимо результат

# Тести
a, b, c = 3, 4, 5
assert (a + b > c and a + c > b and b + c > a)
assert (a != b and b != c and a != c)
a, b, c = 2, 2, 2
assert (a + b > c and a + c > b and b + c > a)
assert (a == b == c)
a, b, c = 5, 5, 8
assert (a + b > c and a + c > b and b + c > a)
assert (a == b and b != c)
a, b, c = 1, 2, 10
assert not (a + b > c)
a, b, c = 1, 2, 3
assert not (a + b > c)
a, b, c = 0, 4, 4
assert not (a > 0)
