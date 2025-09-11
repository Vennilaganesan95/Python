"""
User Input Validator
- Validates Name, Email, Password, Phone
"""

# Set of allowed special characters for password
SPECIAL_CHARS = "!@#$%^&*()-_=+[]{}|;:,.<>?/"

# Validate name
def validate_name(name):
    return name.isalpha() and len(name) >= 2

# Validate email
def validate_email(email):
    email = email.strip()
    return "@" in email and "." in email and len(email) >= 5

# Validate phone number
def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10

# Validate password
def validate_password(password):
    has_special = any(ch in SPECIAL_CHARS for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    return len(password) >= 8 and has_special and has_digit

# Main program
def main():
    # Name
    while True:
        name = input("Enter your name: ")
        if validate_name(name):
            print("✅ Name is valid")
            break
        else:
            print("❌ Name must be only letters and at least 2 characters long.")

    # Email
    while True:
        email = input("Enter your email: ")
        if validate_email(email):
            print("✅ Email is valid")
            break
        else:
            print("❌ Email must contain '@' and '.' and be at least 5 characters.")

    # Phone
    while True:
        phone = input("Enter your phone number (10 digits): ")
        if validate_phone(phone):
            print("✅ Phone is valid")
            break
        else:
            print("❌ Phone must be exactly 10 digits.")

    # Password
    while True:
        password = input("Enter your password: ")
        if validate_password(password):
            print("✅ Password is valid")
            break
        else:
            print("❌ Password must be at least 8 characters, contain a digit, and a special character.")

if __name__ == "__main__":
    main()
