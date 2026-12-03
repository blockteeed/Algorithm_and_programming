try:
    m, n = map(int, input("Введіть кількість рядків і стовпців: ").split())
    a = [list(map(int, input().split())) for _ in range(m)]    # m рядків по n чисел
except ValueError:                   # не цілі числа або невірна кількість значень
    print("Некоректний ввід")
    raise SystemExit

if m <= 0 or n <= 0 or any(len(row) != n for row in a):
    print("Кожен рядок має містити рівно n чисел")
    raise SystemExit

positive = 0
negative = 0
zeros = 0
for row in a:
    for x in row:
        if x > 0:
            positive += 1
        elif x < 0:
            negative += 1
        else:
            zeros += 1

print(f"додатних {positive}, від'ємних {negative}, нулів {zeros}")
