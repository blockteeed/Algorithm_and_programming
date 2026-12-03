VOWELS = "аеєиіїоуюя"                    # голосні
CONSONANTS = "бвгґджзйклмнпрстфхцчшщ"    # приголосні
# «ь» і апостроф — не голосні й не приголосні, тому йдуть до «інших»

s = input("Введіть рядок: ")

vowels = 0        # лічильник голосних
consonants = 0    # лічильник приголосних
others = 0        # усе інше (пробіли, цифри, знаки, ь, латиниця...)

for ch in s.lower():                 # lower(), щоб великі літери рахувались так само
    if ch in VOWELS:
        vowels += 1
    elif ch in CONSONANTS:
        consonants += 1
    else:
        others += 1

print(f"голосних {vowels}, приголосних {consonants}, інших {others}")
