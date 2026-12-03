try:
    a = list(map(int, input("Введіть числа через пробіл: ").split()))
except ValueError:                   # у рядку є не ціле число
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

result = []
for x in a:
    if x not in result:              # додаємо лише при першій появі
        result.append(x)

print(result)
