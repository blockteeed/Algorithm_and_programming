try:
    m, n = map(int, input("Введіть кількість рядків і стовпців: ").split())
    a = [list(map(int, input().split())) for _ in range(m)]    # m рядків по n чисел
except ValueError:                   # не цілі числа або невірна кількість значень
    print("Некоректний ввід")
    raise SystemExit

if m <= 0 or n <= 0 or any(len(row) != n for row in a):
    print("Кожен рядок має містити рівно n чисел")
    raise SystemExit

total = 0
max_i, max_j = 0, 0                  # позиція максимуму (спочатку a[0][0])
min_i, min_j = 0, 0                  # позиція мінімуму
for i in range(m):
    for j in range(n):
        total += a[i][j]
        if a[i][j] > a[max_i][max_j]:    # строго «більше»: при рівності лишається перша позиція
            max_i, max_j = i, j
        if a[i][j] < a[min_i][min_j]:
            min_i, min_j = i, j

print(f"max={a[max_i][max_j]} ({max_i},{max_j}), min={a[min_i][min_j]} ({min_i},{min_j}), сума={total}")
