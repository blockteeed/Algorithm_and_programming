while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

k = 0
parts = []       # список лише для складання рядка виводу
for x in range(2, n + 1):
    prime = True
    d = 2
    while d * d <= x:
        if x % d == 0:
            prime = False
            break
        d += 1
    if prime:
        k += 1
        parts.append(str(x))

print(" ".join(parts), f"({k} чисел)")
