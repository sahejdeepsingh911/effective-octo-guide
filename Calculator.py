operation = input("Enter an operation(- + * / E(for exponentiation)):")
num1 = float(input("Enter the first number:"))
num2 = float(input("Enter the second number:"))
if operation == "-":
    ans = num1 - num2
    print(ans)
elif operation == "+":
    ans = num1 + num2
    print(ans)
elif operation == "*":
    ans = num1 * num2
    print(ans)
elif operation == "/":
    if num2 == 0:
        print("Cannot divide by 0")
    else:
        ans = num1 / num2
        print(ans)
elif operation == "E" or operation == "e":
    ans = num1 ** num2
    print(ans)
else:
    print("Invalid operation")