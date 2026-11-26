while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

r = 0
m = n
while m > 0:
    r = r * 10 + m % 10
    m //= 10

print(r)
