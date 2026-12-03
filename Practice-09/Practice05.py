try:
    m, n = map(int, input("Введіть кількість рядків і стовпців: ").split())
    a = [list(map(int, input().split())) for _ in range(m)]    # m рядків по n чисел
except ValueError:                   # не цілі числа або невірна кількість значень
    print("Некоректний ввід")
    raise SystemExit

if m <= 0 or n <= 0 or any(len(row) != n for row in a):
    print("Кожен рядок має містити рівно n чисел")
    raise SystemExit

if m != n:                         # діагоналі визначені лише для квадратної матриці
    print("Матриця має бути квадратною (m = n)")
    raise SystemExit

above = 0                            # вище головної діагоналі
below = 0                            # нижче головної діагоналі
for i in range(n):
    for j in range(n):
        if i < j:
            above += a[i][j]
        elif i > j:
            below += a[i][j]
        # елементи з i == j (діагональ) не враховуємо

print(f"вище = {above}, нижче = {below}")
