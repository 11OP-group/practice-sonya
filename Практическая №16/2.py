allowed = set(input().split())
incoming = input().split()

for user_id in incoming:
    if user_id in allowed:
        print("OK")
    else:
        print("ADDED")
        allowed.add(user_id)