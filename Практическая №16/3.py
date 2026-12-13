server_a = set(input().split())
server_b = set(input().split())

common = server_a & server_b
lost = server_a - server_b

print("Общие:", " ".join(sorted(common)))
print("Потерянные:", " ".join(sorted(lost)))