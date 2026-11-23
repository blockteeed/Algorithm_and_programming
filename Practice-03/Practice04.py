import math

# Читаємо радіус (може бути дійсним)
r = float(input("Введіть радіус кола: "))

c = 2 * math.pi * r   # довжина кола: C = 2πr
s = math.pi * r ** 2  # площа круга: S = πr²

print(f"C = {c:.2f}, S = {s:.2f}")
