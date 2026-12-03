s = input("Введіть рядок: ")

result = []                          # рядки незмінні, тому будуємо список символів
count = 0                            # кількість замін
for ch in s:
    if ch in "0123456789":           # цифри 0-9
        result.append("#")
        count += 1
    else:
        result.append(ch)            # решта без змін

print(f"\"{''.join(result)}\", замін {count}")
