print("🔐 Create a Secure Password")
print("Password must be at least 8 characters long, contain a digit, and a capital letter.\n")

while True:
    password = input("Enter your password: ")

    # Flags for validation
    length_ok = len(password) >= 8
    digit_ok = any(char.isdigit() for char in password)
    capital_ok = any(char.isupper() for char in password)

    # Show error messages for failed checks
    if not length_ok:
        print("❌ Password must be at least 8 characters long.\n")
        continue
    if not digit_ok:
        print("❌ Password must contain at least one digit.\n")
        continue
    if not capital_ok:
        print("❌ Password must contain at least one uppercase letter.\n")
        continue

    # All checks passed
    print("✅ Password setup successful!")
    break
