while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

s = 0
for d in range(1, n // 2 + 1):
    if n % d == 0:
        s += d

print("досконале" if s == n else "не досконале")
