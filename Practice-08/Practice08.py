try:
    a = list(map(int, input("Введіть числа через пробіл: ").split()))
except ValueError:                   # у рядку є не ціле число
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

try:
    k = int(input("Введіть k: "))
except ValueError:
    print("k має бути цілим числом")
    raise SystemExit

n = len(a)
if n == 0:
    print([])
else:
    k = k % n                        # зсув на n позицій повертає список назад, тож беремо остачу
    result = []
    for i in range(n):
        result.append(a[(i + k) % n])    # елемент, що стоїть на k позицій правіше (по колу)

    print(result)
