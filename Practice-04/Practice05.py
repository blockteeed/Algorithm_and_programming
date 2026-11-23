days = int(input("Введіть кількість днів: "))  # Читаємо кількість днів

weeks = days // 7   # повних тижнів
rest = days % 7     # днів, що лишилися

print(f"{weeks} тиж {rest} дн")
