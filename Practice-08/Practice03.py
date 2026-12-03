try:
    a = list(map(int, input("Введіть числа через пробіл: ").split()))
except ValueError:                   # у рядку є не ціле число
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

positive = 0
negative = 0
zeros = 0
for x in a:
    if x > 0:
        positive += 1
    elif x < 0:
        negative += 1
    else:
        zeros += 1

print(f"додатних {positive}, від'ємних {negative}, нулів {zeros}")
