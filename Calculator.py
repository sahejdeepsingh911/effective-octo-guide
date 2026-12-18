import math

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return None
    else:
        return num1 / num2

def power(num1, num2):
    return num1**num2

def modulus(num1, num2):
    if num2 == 0:
        return None
    else:
        return num1 % num2

def floor(num1, num2):
    if num2 == 0:
        return None
    else:
        return num1 // num2

def percent(num1, num2):
    return num1 * num2 / 100

while True:
    operation = input(
        "Enter an operation(- + * / S(for square root) E(for exponentiation) M(for modulus) F(for floor division) P(for percentage)):").lower()
    valid_operations = ("+", "-", "*", "/", "s", "square root", "e", "exponentiation", "m", "modulus", "f", "floor division", "p", "percentage")
    if operation not in valid_operations:
        print("Invalid Operation")
        continue

    if operation in ("s", "square root"):
        try:
            sqrtnum = float(input("Enter the number"))
        except ValueError:
            print("Invalid number")
            continue

        if sqrtnum < 0:
            print("Cannot find the square root of a negative number")
        else:
            ans = math.sqrt(sqrtnum)
            print(ans)

    else:
        try:
            num1 = float(input("Enter the first number:"))
        except ValueError:
            print("Invalid number")
            continue

        try:
            num2 = float(input("Enter the second number:"))
        except ValueError:
            print("Invalid number")
            continue

        if operation == "-":
            ans = subtract(num1, num2)
            print(ans)

        elif operation == "+":
            ans = add(num1, num2)
            print(ans)

        elif operation == "*":
            ans = multiply(num1, num2)
            print(ans)

        elif operation == "/":
            ans = divide(num1, num2)
            if ans is None:
                print("Cannot divide by 0")
            else:
                print(ans)

        elif operation in ("e", "exponentiation"):
            ans = power(num1, num2)
            print(ans)

        elif operation in ("m", "modulus"):
            ans = modulus(num1, num2)
            if ans is None:
                print("Cannot divide by 0")
            else:
                print(ans)

        elif operation in ("f", "floor division"):
            ans = floor(num1, num2)
            if ans is None:
                print("Cannot divide by 0")
            else:
                print(ans)
        elif operation in ("p", "percentage"):
            ans = percent(num1, num2)
            print(ans)

        else:
            print("Invalid Operation")

    again = input("Calculate again? (yes/no):").lower()
    if again != "yes":
        print("Calculator closed")
        break
