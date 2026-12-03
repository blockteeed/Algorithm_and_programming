try:
    m, n = map(int, input("Введіть кількість рядків і стовпців: ").split())
    a = [list(map(int, input().split())) for _ in range(m)]    # m рядків по n чисел
except ValueError:                   # не цілі числа або невірна кількість значень
    print("Некоректний ввід")
    raise SystemExit

if m <= 0 or n <= 0 or any(len(row) != n for row in a):
    print("Кожен рядок має містити рівно n чисел")
    raise SystemExit

# t має n рядків і m стовпців; елемент a[i][j] стає t[j][i]
t = [[a[i][j] for i in range(m)] for j in range(n)]

for row in t:
    print(" ".join(f"{x:4d}" for x in row))
