try:
    a = list(map(int, input("Введіть числа через пробіл: ").split()))
except ValueError:                   # у рядку є не ціле число
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

result = []
for i in range(len(a) - 1, -1, -1):  # індекси від останнього до 0 з кроком -1
    result.append(a[i])

print(result)
