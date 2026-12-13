server1 = set(input().split())
server2 = set(input().split())
server3 = set(input().split())

all_ips = server1 | server2 | server3
common = server1 & server2 & server3

result = all_ips - common

print(" ".join(sorted(result)))