while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

f = 1
total = 0
for i in range(1, n + 1):
    f *= i          # f = i!
    total += f

print(f"{n}! = {f}, сума = {total}")
