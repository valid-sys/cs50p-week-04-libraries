while True:
    num = input("Fraction: ")
    try:
        x, y = num.split("/")
        x = int(x)
        y = int(y)
        fraction = x / y

        if x > y or x < 0 or y < 0:
            continue

        break
    except (ValueError, ZeroDivisionError):
        continue

percentage = round(fraction * 100)

if percentage >= 99:
    print("F")
elif percentage <= 1:
    print("E")
else:
    print(f"{percentage}%")
