
n = int(input("введите количество чисел: "))

maximum = 0
second = 0  # второе по величине число

for i in range(n):
    number = int(input("введите число: "))
    if number > maximum:  # проверка, больше ли число максимального
        second = maximum  # старый максимум становится вторым
        maximum = number
    elif number > second:
        second = number

print(maximum)
print(second)