#задача 2

n = int(input())
symbols = []

for i in range(n):
    word = input()
    symbols.extend(word)

print(symbols)