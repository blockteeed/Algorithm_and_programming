try:
    a = list(map(int, input("Введіть числа через пробіл: ").split()))
except ValueError:                   # у рядку є не ціле число
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

even_sum = 0                         # сума елементів з парними індексами (0, 2, 4...)
odd_sum = 0                          # сума елементів з непарними індексами (1, 3, 5...)
for i in range(len(a)):
    if i % 2 == 0:
        even_sum += a[i]
    else:
        odd_sum += a[i]

print(f"парні індекси {even_sum}, непарні {odd_sum}")
