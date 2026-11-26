while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

s = 0
p = 1
m = n
while m > 0:
    d = m % 10
    s += d
    p *= d
    m //= 10

print(f"сума = {s}, добуток = {p}")
