
while  True:
    try:
        Fraction = input("Fraction: ")
        x, y = Fraction.split("/")
        x = int(x)
        y = int(y)
        result = x/y
        if x > y:
            continue
        break
    except (ValueError):
        pass
    except (ZeroDivisionError):
        pass
percentage = result * 100
if percentage <= 1:
    print("E")
elif percentage >= 99:
    print("F")
else:
    print(f"{percentage:.0f}%")

