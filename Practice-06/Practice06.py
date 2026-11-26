while True:
    n = int(input("Введіть натуральне n: "))
    if n > 0:
        break

if n == 1:
    print("ні просте, ні складене")
else:
    prime = True
    d = 2
    while d * d <= n:
        if n % d == 0:
            prime = False
            break
        d += 1
    print("просте" if prime else "складене")
