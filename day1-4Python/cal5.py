print("🔢 Welcome to the Basic Calculator App")
print("Operations: + for Add, - for Subtract, * for Multiply, / for Divide")
print("Enter 'q' at any time to quit.\n")

while True:
    op = input("Enter operation (+, -, *, /) or 'q' to quit: ")

    if op.lower() == 'q':
        print("👋 Calculator exited. Goodbye!")
        break

    if op not in ['+', '-', '*', '/']:
        print("❌ Invalid operation. Please enter +, -, *, /, or q.\n")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("❌ Invalid input. Please enter numeric values.\n")
        continue

    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 == 0:
            print("⚠️ Cannot divide by zero.\n")
            continue
        result = num1 / num2

    print(f"✅ Result: {num1} {op} {num2} = {result}\n")
