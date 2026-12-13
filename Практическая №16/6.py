department1 = set(map(int, input().split()))
department2 = set(map(int, input().split()))
department3 = set(map(int, input().split()))

all_employees = department1 | department2 | department3

ghosts = set(range(11)) - all_employees

print(*sorted(ghosts))