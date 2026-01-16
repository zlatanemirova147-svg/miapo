a = int(input("Введите число а: "))
b = int(input("Введите число b: "))
c = input('''Введите знак операции:
    "+" = плюс
    "-" = минус
    "*" = умножить
    "/" = разделить
    "^" = возвести в степень
''')
d = 0
if c == '+':
    d = a + b
    print(f"{a} {c} {b} = {d}")
elif c == '-':
    d = a - b
    print(f"{a} {c} {b} = {d}")
elif c == '*':
    d = a * b
    print(f"{a} {c} {b} = {d}")
elif c == '/':
    d = a / b
    print(f"{a} {c} {b} = {d}")
elif c == '^':
    d = a ** b
    print(f"{a} {c} {b} = {d}")
