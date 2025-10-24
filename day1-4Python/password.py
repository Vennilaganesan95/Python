# List of passwords to check
passwords = ["Hello123!", "weak", "Pass123", "My$ecureP@ss", "12345678"]

# Special characters to check
special_chars = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/\\`~"

print("--- Password Strength Checker ---\n")

for pwd in passwords:
    has_digit = False
    has_upper = False
    has_special = False

    # Check each character
    for char in pwd:
        if char.isdigit():
            has_digit = True
        elif char.isupper():
            has_upper = True
        elif char in special_chars:
            has_special = True

    # Check length
    if len(pwd) >= 8 and has_digit and has_upper and has_special:
        strength = "✅ Strong"
    else:
        strength = "❌ Weak"

    print(f"Password: {pwd.ljust(15)} -> {strength}")
