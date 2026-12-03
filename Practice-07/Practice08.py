s = input("Введіть рядок зі слів: ")

words = s.split()
big_words = []                       # слова з великої літери
abbreviation = ""                    # абревіатура

for w in words:
    # перша літера велика, решта без змін (capitalize() робить решту малими)
    big_words.append(w[0].upper() + w[1:])
    abbreviation += w[0].upper()

print(f"\"{' '.join(big_words)}\", {abbreviation}")
