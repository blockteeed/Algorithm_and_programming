try:
    a = list(map(int, input("Введіть числа через пробіл: ").split()))
except ValueError:                   # у рядку є не ціле число
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

if len(a) == 0:
    print("Список порожній")
    raise SystemExit

max_i = 0                            # індекс максимуму (спочатку вважаємо першим)
min_i = 0                            # індекс мінімуму
for i in range(1, len(a)):
    if a[i] > a[max_i]:              # строго «більше»: при рівності лишається перший індекс
        max_i = i
    if a[i] < a[min_i]:
        min_i = i

print(f"max={a[max_i]} (індекс {max_i}), min={a[min_i]} (індекс {min_i})")
