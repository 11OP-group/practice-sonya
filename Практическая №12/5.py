n = int(input("Введите количество чисел: "))

maximum = float('-inf')
second = float('-inf')

for i in range(n):
    number = int(input("Введите число: "))

    if number > maximum:
        second = maximum
        maximum = number
    elif number > second:
        second = number

print(maximum)
print(second)