# Define a custom exception for invalid operations
class InvalidOperationError(Exception):
    def __init__(self, operator):
        super().__init__(f"Invalid operator: '{operator}'. Please use +, -, *, /, or %.")

# Function to log exceptions
def log_exception(error):
    with open("calculator_errors.log", "a") as f:
        f.write(f"{type(error).__name__}: {error}\n")

# Smart Calculator function
def smart_calculator():
    try:
        num1 = input("Enter first number: ")
        num1 = float(num1)  # may raise ValueError

        num2 = input("Enter second number: ")
        num2 = float(num2)  # may raise ValueError

        operator = input("Enter operator (+, -, *, /, %): ")

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                raise ZeroDivisionError("Cannot divide by zero.")
            result = num1 / num2
        elif operator == "%":
            if num2 == 0:
                raise ZeroDivisionError("Cannot modulo by zero.")
            result = num1 % num2
        else:
            raise InvalidOperationError(operator)  # custom exception

    except ValueError as ve:
        print("Error: Please enter numeric values only.")
        log_exception(ve)
    except ZeroDivisionError as zde:
        print(f"Error: {zde}")
        log_exception(zde)
    except InvalidOperationError as ioe:
        print(f"Error: {ioe}")
        log_exception(ioe)
    else:
        print(f"Result: {result}")
    finally:
        print("Calculation attempt complete.")

# Run the calculator
if __name__ == "__main__":
    smart_calculator()
