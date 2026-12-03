try:
    a = list(map(int, input("Введіть перший відсортований список: ").split()))
    b = list(map(int, input("Введіть другий відсортований список: ").split()))
except ValueError:
    print("Потрібно вводити цілі числа через пробіл")
    raise SystemExit

result = []
i = 0                                # поточна позиція в a
j = 0                                # поточна позиція в b
while i < len(a) and j < len(b):
    if a[i] <= b[j]:                 # беремо менший з двох поточних елементів
        result.append(a[i])
        i += 1
    else:
        result.append(b[j])
        j += 1

# один зі списків скінчився; решта іншого вже відсортована, дописуємо її
while i < len(a):
    result.append(a[i])
    i += 1
while j < len(b):
    result.append(b[j])
    j += 1

print(result)
