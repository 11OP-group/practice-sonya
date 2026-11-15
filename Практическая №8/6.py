
secret = 9

for i in range(3):
    number = int(input("угадайте число от 1 до 10: "))

    if number == secret:
        print("угадали!")
        break
    elif number < secret:
        print("неверно, число больше")
    else:
        print("неверно, число меньше")

else:
    print("попытки закончились. загаданное число:", secret)