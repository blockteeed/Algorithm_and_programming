s = input("Введіть рядок: ")

# Залишаємо лише літери й цифри в нижньому регістрі.
# Збираємо у список і з'єднуємо через join (ефективніше, ніж += у циклі).
letters = []
for ch in s:
    if ch.isalnum():                 # літера або цифра
        letters.append(ch.lower())
clean = "".join(letters)

# Паліндром читається однаково в обидва боки
if clean == clean[::-1]:
    print("так")
else:
    print("ні")
