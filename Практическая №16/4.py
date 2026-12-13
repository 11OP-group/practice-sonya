cia = set(input().split())
mi6 = set(input().split())
kgb = set(input().split())

agents = (cia & mi6) - kgb

print(" ".join(sorted(agents, reverse=True)))