print("=======================================")
print("Calculator")
print("=======================================")
while True:
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        
    except ValueError:
        print("Invalid input! Please enter numeric values.")

    except Exception as e:
        print("An unexpected error occurred:", str(e))

    else:
        while True:
            op = input("Enter Operation (+, -, *, /): ")
            print("=======================================")
            if op == "+":
                print("Addition of", a, "and", b, "is:", a + b)
            elif op == "-":
                print("Subtraction of", a, "and", b, "is:", a - b)
            elif op == "*":
                print("Multiplication of", a, "and", b, "is:", a * b)
            elif op == "/":
                try:
                    division = a / b
                except ZeroDivisionError:
                    print("Error! Division by zero is not allowed.")
                else:
                    print("Division of", a, "and", b, "is:", round(division, 2))
            else:
                print("Invalid operation! Please enter one of the following: +, -, *, /")

            repeat = input("Do you want to perform another operation? (y/n): ")
            if repeat != "y":
                break
        repeat = input("Do you want to perform another calculation? (y/n): ")
        if repeat != "y":
            break
print("Thank you for using the calculator.")
print("=======================================")

