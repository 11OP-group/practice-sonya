ip_address = input()

parts = ip_address.split(".")

if len(parts) == 4 and all(part.isdigit() for part in parts):
    numbers = [int(part) for part in parts]

    if all(0 <= number <= 255 for number in numbers):
        print("ДА")
    else:
        print("НЕТ")
else:
    print("НЕТ")