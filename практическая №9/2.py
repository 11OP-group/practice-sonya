count = 0

#счетчик людей между Александрой и Левоном
found = False
# флаг покажет встретили ли Александру

while True:
    name = input("Введите имя: ")

    if name == "Александра":
        found = True

    elif name == "Левон":
        break

    elif found:
        count += 1

print(count)
