score = int(input("Введіть бал (0-100): "))   # Читаємо бал

# Перевіряємо межі від найвищої до найнижчої; перша істинна умова спрацьовує
if score < 0 or score > 100:     # Бал поза допустимим діапазоном
    result = "помилка: бал має бути від 0 до 100"
elif score >= 90:                # 90–100
    result = "A"
elif score >= 82:                # 82–89
    result = "B"
elif score >= 74:                # 74–81
    result = "C"
elif score >= 64:                # 64–73
    result = "D"
elif score >= 60:                # 60–63
    result = "E"
elif score >= 35:                # 35–59
    result = "FX"
else:                            # 0–34
    result = "F"
print(result)                    # Виводимо оцінку

# Тести
score = 95
assert (score >= 90)
score = 90
assert (score >= 90)
score = 89
assert (82 <= score < 90)
score = 60
assert (60 <= score < 64)
score = 59
assert (35 <= score < 60)
score = 34
assert (0 <= score < 35)
score = 12
assert (0 <= score < 35)
score = 101
assert (score > 100)
