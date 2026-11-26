while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

a, b = 0, 1
total = 0
parts = []       # список лише для складання рядка виводу
for _ in range(n):
    total += a
    parts.append(str(a))
    a, b = b, a + b

print(" ".join(parts) + f", сума = {total}")
