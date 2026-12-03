s = input("Введіть рядок зі слів, розділених пробілами: ")

words = s.split()                    # split() без аргументу ділить за будь-якою кількістю пробілів

if len(words) == 0:
    print("Слів немає")
else:
    longest = words[0]               # вважаємо найдовшим перше слово
    for w in words:
        if len(w) > len(longest):    # строго «більше»: при рівності лишається перше
            longest = w

    print(f"Кількість слів: {len(words)}, найдовше \"{longest}\"")
