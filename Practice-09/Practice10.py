try:
    m, k = map(int, input("Введіть розміри першої матриці (рядки стовпці): ").split())
    a = [list(map(int, input().split())) for _ in range(m)]
    k2, n = map(int, input("Введіть розміри другої матриці (рядки стовпці): ").split())
    b = [list(map(int, input().split())) for _ in range(k2)]
except ValueError:
    print("Некоректний ввід")
    raise SystemExit

if any(len(row) != k for row in a) or any(len(row) != n for row in b):
    print("Кожен рядок має містити стільки чисел, скільки вказано стовпців")
    raise SystemExit

if k != k2:                          # множення можливе, лише якщо стовпців першої = рядків другої
    print(f"Помилка: розміри несумісні ({m}x{k} та {k2}x{n})")
    raise SystemExit

c = [[0] * n for _ in range(m)]      # окремі рядки, а не [[0] * n] * m
for i in range(m):
    for j in range(n):
        for t in range(k):
            c[i][j] += a[i][t] * b[t][j]

for row in c:
    print(" ".join(f"{x:4d}" for x in row))
