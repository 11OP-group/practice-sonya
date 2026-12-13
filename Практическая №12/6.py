secret = 7

for i in range(3):
    number = int(input("Угадайте число от 1 до 10: "))

    if number == secret:
        print("Угадали!")
        break
    elif number < secret:
        print("Неверно, число больше")
    else:
        print("Неверно, число меньше")

else:
    print("Попытки закончились. Загаданное число:", secret)