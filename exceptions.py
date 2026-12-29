import math


def main():
    while True:
        try:
            num1 = float(input("What's the 1st number?: "))
            num2 = float(input("What's the 2nd number?: "))
        except ValueError:
            print("Write a number like 1, 2, 3... not text!")
            continue

        result = math_calculator(num1, num2)
        print(result)

        again = input("Try again? Y/N ").lower().strip()
        if not again.startswith("y"):
            break


def math_calculator(num1, num2):
    op = input("Available operations are: +, -, *, /, %, ** — choose one: ").strip()
    try:
        if op == "+":
            return num1 + num2
        elif op == "-":
            return num1 - num2
        elif op == "*":
            return num1 * num2
        elif op == "/":
            return num1 / num2
        elif op == "%":
            return num1 % num2
        elif op == "**":
            return num1 ** num2
        else:
            return "Try an available operation from the list."
    except ZeroDivisionError:
        return "Cannot divide or get remainder by zero!"


if __name__ == "__main__":
    main()
