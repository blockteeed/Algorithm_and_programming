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

# елемент нової матриці b[i][j] беремо зі старої a[n-1-j][i]
b = [[a[n - 1 - j][i] for j in range(n)] for i in range(n)]

for row in b:
    print(" ".join(f"{x:4d}" for x in row))
