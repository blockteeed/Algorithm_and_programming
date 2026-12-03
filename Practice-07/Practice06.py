s = input("Введіть рядок: ")
c = input("Введіть символ: ")

if len(c) != 1:                      # потрібен рівно один символ
    print("Потрібно ввести один символ")
else:
    indexes = []                     # позиції входжень
    for i in range(len(s)):          # перебір за індексами
        if s[i] == c:
            indexes.append(i)

    print(f"{len(indexes)} разів, індекси", *indexes)   # * розгортає список через пробіл
