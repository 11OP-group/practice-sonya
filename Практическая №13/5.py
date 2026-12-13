numbers = list(map(int, input().split()))

pairs = 0

for number in set(numbers):
    count = numbers.count(number)
    pairs += count * (count - 1) // 2

print(pairs)