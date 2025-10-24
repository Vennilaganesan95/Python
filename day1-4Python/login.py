# Login System with Multiple Roles

# Predefined login credentials
correct_username = "ABCDE"
correct_password = "12345"

# Input from user
username = input("Enter username: ")
password = input("Enter password: ")

# Check credentials
if username == correct_username and password == correct_password:
    print("Login successful ✅")
    
    # Ask for role
    role = input("Enter your role (admin/user/guest): ").lower()

    # Role-based access
    if role == "admin":
        print("Welcome Admin! You have full access.")
    elif role == "user":
        print("Welcome User! You have limited access.")
    elif role == "guest":
        print("Welcome Guest! You have view-only access.")
    else:
        print("Unknown role. Access denied.")
else:
    print("Login failed ❌ Invalid username or password.")
