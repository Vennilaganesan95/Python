# Custom exception for weak password
class PasswordTooWeakError(Exception):
    def __init__(self, password):
        super().__init__(f"Password '{password}' is too weak. Must be at least 8 characters, include letters and numbers.")

# Function to log invalid fields/errors
def log_invalid_field(error):
    with open("registration_errors.log", "a") as f:
        f.write(f"{type(error).__name__}: {error}\n")

# Function to validate password strength
def validate_password(password):
    if len(password) < 8 or not any(char.isdigit() for char in password) or not any(char.isalpha() for char in password):
        raise PasswordTooWeakError(password)

# Function for user registration
def register_user():
    try:
        name = input("Enter your name: ")
        email = input("Enter your email: ")
        age = input("Enter your age: ")
        password = input("Enter your password: ")

        # Pre-checks using assert
        assert isinstance(name, str), "Name must be a string."
        assert isinstance(email, str), "Email must be a string."

        # Age validation
        try:
            age = int(age)
        except ValueError:
            raise ValueError("Age must be an integer.")

        if age < 13:
            raise ValueError("You must be at least 13 years old to register.")

        # Password validation
        validate_password(password)

    except (ValueError, TypeError, PasswordTooWeakError, AssertionError) as e:
        print(f"Error: {e}")
        log_invalid_field(e)
    else:
        print(f"Registration successful for {name}, age {age}, email {email}")
    finally:
        print("Registration attempt complete.")

# Run the registration validator
if __name__ == "__main__":
    register_user()
