import math

# Читаємо чотири числа: x1 y1 x2 y2
x1, y1, x2, y2 = map(float, input("Введіть координати x1 y1 x2 y2 через пробіл: ").split())

# math.hypot(dx, dy) = sqrt(dx² + dy²) — відстань між точками
d = math.hypot(x2 - x1, y2 - y1)

print(f"d = {d:.2f}")
