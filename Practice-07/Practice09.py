s = input("Введіть рядок (латиницею): ")
try:
    k = int(input("Введіть зсув k: "))
except ValueError:                   # введено не ціле число
    print("k має бути цілим числом")
    raise SystemExit

result = []
for ch in s:
    if "a" <= ch <= "z":             # мала латинська літера
        base = ord("a")              # ord() — код символу
    elif "A" <= ch <= "Z":           # велика латинська літера
        base = ord("A")
    else:                            # інші символи не змінюємо
        result.append(ch)
        continue

    # номер літери (0..25) + зсув; % 26 замикає алфавіт у коло
    # (працює і для k > 26, і для від'ємного k)
    shifted = (ord(ch) - base + k) % 26
    result.append(chr(base + shifted))   # chr() — символ за кодом

print("Результат:", "".join(result))
