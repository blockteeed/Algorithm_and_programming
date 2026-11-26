while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

k = 0
parts = []       # список лише для складання рядка виводу
for d in range(1, n + 1):
    if n % d == 0:
        k += 1
        parts.append(str(d))

print(" ".join(parts), f"({k} дільників)")
