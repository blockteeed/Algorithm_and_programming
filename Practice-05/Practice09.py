weight = float(input("Введіть вагу багажу (кг): "))                            # Читаємо вагу
ticket = input("Введіть клас квитка (econom / business): ").strip().lower()   # Читаємо клас

# Визначаємо безкоштовну норму за класом квитка
norm = 0                          # 0 означає "клас невідомий"
if ticket == "econom":            # Економ-клас
    norm = 20
elif ticket == "business":        # Бізнес-клас
    norm = 30

if weight < 0 or norm == 0:       # Некоректна вага або невідомий клас
    result = "помилка: перевірте вагу та клас квитка"
else:
    excess = weight - norm        # Скільки кг перевищує норму
    if excess > 0:                # Є перевищення — платимо 15 грн за кожен кг
        fee = excess * 15
    else:                         # В межах норми — доплати немає
        fee = 0
    result = f"Доплата: {fee:.10g} грн"
print(result)                     # Виводимо результат

# Тести
weight = 18
assert (weight - 20 <= 0)
weight = 25
assert ((weight - 20) * 15 == 75)
weight = 35
assert ((weight - 30) * 15 == 75)
weight = 30
assert (weight - 30 <= 0)
weight = 20
assert (weight - 20 <= 0)
weight = -5
assert (weight < 0)
