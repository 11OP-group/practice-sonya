m = int(input("Введите начальное количество: "))
p = int(input("Введите процент увеличения: "))
n = int(input("Введите количество дней: "))

population = m

for day in range(1, n + 1):
    population = population * (1 + p / 100)
    print(day, round(population, 2))