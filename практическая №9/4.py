n = int(input("Введите число: "))
last = n % 10 # получаем последнюю цифру числа
count_3 = 0 # считает кол-во 3
count_last = 0 # считает сколько раз встречается последняя цифра
count_even = 0 # считает четные цифры
sum_big = 0 # хранит сумму цифр больше 5
multiply = 1 # переменная произведения цифр
count_0_5 = 0 # считает нули и пятерки

while n > 0:
    digit = n % 10 # последняя цифра числа

    if digit == 3: # является ли сумма 3?
        count_3 += 1

    if digit == last:
        count_last += 1

    if digit % 2 == 0:
        count_even += 1

    if digit > 5: # если цифра > 5, прибавляем ее к сумме
        sum_big += digit

    if digit > 7: # если цифра > 7, умножаем ее на произведение
        multiply *= digit

    if digit == 0 or digit == 5: # проверяем, = ли цифра 0 или 5
        count_0_5 += 1

    n //= 10 # удаляем последнюю цифру, чтобы перейти к следующей

print(count_3)
print(count_last)
print(count_even)
print(sum_big)
print(multiply)
print(count_0_5)