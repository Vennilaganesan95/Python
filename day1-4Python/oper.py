# Basic Calculator App

# Prompt user for input
num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, %, //, **): ")
num2 = float(input("Enter second number: "))

# Perform operation using if-elif-else
if operator == '+':
    result = num1 + num2
    print(f"Result: {num1} + {num2} = {result}")

elif operator == '-':
    result = num1 - num2
    print(f"Result: {num1} - {num2} = {result}")

elif operator == '*':
    result = num1 * num2
    print(f"Result: {num1} * {num2} = {result}")

elif operator == '/':
    if num2 != 0:
        result = num1 / num2
        print(f"Result: {num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")

elif operator == '%':
    if num2 != 0:
        result = num1 % num2
        print(f"Result: {num1} % {num2} = {result}")
    else:
        print("Error: Modulo by zero is not allowed.")

elif operator == '//':
    if num2 != 0:
        result = num1 // num2
        print(f"Result: {num1} // {num2} = {result}")
    else:
        print("Error: Floor division by zero is not allowed.")

elif operator == '**':
    result = num1 ** num2
    print(f"Result: {num1} ** {num2} = {result}")

else:
    print("Invalid operator. Please use +, -, *, /, %, //, or **")
