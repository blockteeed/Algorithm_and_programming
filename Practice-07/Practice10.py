s = input("Введіть рядок: ")

counts = {}                          # символ -> скільки разів зустрівся
for ch in s:
    if ch == " ":                    # пробіли не враховуємо
        continue
    counts[ch] = counts.get(ch, 0) + 1   # get(ch, 0): якщо символу ще немає, береться 0

if not counts:
    print("У рядку немає символів, крім пробілів")
else:
    best = None                      # найчастіший символ
    best_count = 0
    for ch in counts:                # при рівності обирається символ, що зустрівся раніше
        if counts[ch] > best_count:
            best = ch
            best_count = counts[ch]

    print(f"'{best}', {best_count} разів")
