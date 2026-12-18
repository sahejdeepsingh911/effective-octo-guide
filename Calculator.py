import math

while True:
    operation = input("Enter an operation(- + * / S(for square root) E(for exponentiation) M(for modulus) F(for floor division)):")
    operation = operation.lower()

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

     elif operation in ("e", "exponentiation"):
            ans = num1 ** num2
            print(ans)

     elif operation in ("m", "modulus"):
            if num2 == 0:
                print("Cannot divide by 0")
            else:
                ans = num1 % num2
                print(ans)

     elif operation in ("f", "floor division"):
            if num2 == 0:
                print("Cannot divide by 0")
            else:
                ans = num1 // num2
                print(ans)

     else:
            print("Invalid Operation")

    again = input("Calculate again? (yes/no):").lower()
    if again != "yes":
        print("Calculator closed")
        break 
