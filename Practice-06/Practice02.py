while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

k = 0
even = 0
m = n
while m > 0:
    d = m % 10
    k += 1
    if d % 2 == 0:
        even += 1
    m //= 10

print(f"цифр = {k}, парних = {even}")
