while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

mx = n % 10      # початкове значення — остання цифра
mn = n % 10
m = n // 10
while m > 0:
    d = m % 10
    if d > mx:
        mx = d
    if d < mn:
        mn = d
    m //= 10

print(f"max = {mx}, min = {mn}")
