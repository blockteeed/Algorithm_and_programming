year = int(input("Введіть рік: "))   # Читаємо рік

# Високосний: кратний 4, але не кратний 100, або кратний 400
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:   # Умова високосного року
    result = "так"
else:
    result = "ні"
print(f"{year}: {result}")   # Виводимо результат

# Тести
year = 2024
assert (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
year = 1900
assert not ((year % 4 == 0 and year % 100 != 0) or year % 400 == 0)
year = 2000
assert (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
year = 2023
assert not ((year % 4 == 0 and year % 100 != 0) or year % 400 == 0)
year = 2100
assert not ((year % 4 == 0 and year % 100 != 0) or year % 400 == 0)
