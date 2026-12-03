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

main_diag = 0
anti_diag = 0
for i in range(n):
    main_diag += a[i][i]             # головна: i == j
    anti_diag += a[i][n - 1 - i]     # побічна: i + j == n - 1

print(f"головна = {main_diag}, побічна = {anti_diag}")
