try:
    a = list(map(int, input("Введіть числа через пробіл: ").split()))
except ValueError:                   # у рядку є не ціле число
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

if len(a) == 0:
    print("Список порожній")
    raise SystemExit

total = 0                            # сума
product = 1                          # добуток (початкове значення 1, бо множимо)
for x in a:
    total += x
    product *= x

n = len(a)
print(f"сума {total}, добуток {product}, n={n}, середнє {total / n:.2f}")
