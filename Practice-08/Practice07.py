try:
    a = list(map(int, input("Введіть числа через пробіл: ").split()))
except ValueError:                   # у рядку є не ціле число
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

removed = 0                          # скільки елементів видалено
i = 0
while i < len(a):
    if a[i] < 0:
        del a[i]                     # видаляємо на місці; i не збільшуємо,
        removed += 1                 # бо наступний елемент зсунувся на позицію i
    else:
        i += 1

print(f"{a}, видалено {removed}")
