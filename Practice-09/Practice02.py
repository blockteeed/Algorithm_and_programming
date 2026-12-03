try:
    m, n = map(int, input("Введіть кількість рядків і стовпців: ").split())
    a = [list(map(int, input().split())) for _ in range(m)]    # m рядків по n чисел
except ValueError:                   # не цілі числа або невірна кількість значень
    print("Некоректний ввід")
    raise SystemExit

if m <= 0 or n <= 0 or any(len(row) != n for row in a):
    print("Кожен рядок має містити рівно n чисел")
    raise SystemExit

row_sums = []
for i in range(m):                   # сума i-го рядка
    row_sums.append(sum(a[i]))

col_sums = []
for j in range(n):                   # сума j-го стовпця
    s = 0
    for i in range(m):
        s += a[i][j]
    col_sums.append(s)

print("рядки:", *row_sums)
print("стовпці:", *col_sums)
