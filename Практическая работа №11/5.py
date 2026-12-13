#задача 5

numbers = list(map(int, input().split()))

count = 0

for number in set(numbers):
    amount = numbers.count(number)
    count += amount * (amount - 1) // 2

print(count)