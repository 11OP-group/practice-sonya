
n = int(input("введите число: "))
total = 0  # переменная для хранения суммы

for i in range(1, n + 1):
    if i % 2 == 0:
        total -= i  # вычитает четное число
    else:
        total += i  # прибавляет нечетное число

print(total)