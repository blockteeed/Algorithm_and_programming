try:
    m, n = map(int, input("Введіть кількість рядків і стовпців: ").split())
    a = [list(map(int, input().split())) for _ in range(m)]    # m рядків по n чисел
except ValueError:                   # не цілі числа або невірна кількість значень
    print("Некоректний ввід")
    raise SystemExit

if m <= 0 or n <= 0 or any(len(row) != n for row in a):
    print("Кожен рядок має містити рівно n чисел")
    raise SystemExit

try:
    r1, r2 = map(int, input("Введіть номери двох рядків: ").split())
    c1, c2 = map(int, input("Введіть номери двох стовпців: ").split())
except ValueError:
    print("Потрібно ввести по два цілих номери")
    raise SystemExit

if not (0 <= r1 < m and 0 <= r2 < m and 0 <= c1 < n and 0 <= c2 < n):
    print("Номер виходить за межі матриці")
    raise SystemExit

a[r1], a[r2] = a[r2], a[r1]          # обмін цілих рядків

print("Після обміну рядків:")
for row in a:
    print(" ".join(f"{x:4d}" for x in row))

for i in range(m):                   # обмін стовпців: у кожному рядку міняємо два елементи
    a[i][c1], a[i][c2] = a[i][c2], a[i][c1]

print("Після обміну стовпців:")
for row in a:
    print(" ".join(f"{x:4d}" for x in row))
