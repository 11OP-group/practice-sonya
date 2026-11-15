
count = 0  # счетчик четных чисел

for i in range(22):
    number = int(input("введите число: "))
    if number % 2 == 0:  # проверка, делится число на 2 без остатка
        count += 1  # увеличивает счетчик на единицу

if count == 22:
    print("YES")
else:
    print("NO")


