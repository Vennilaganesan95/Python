# Predefined correct credentials
correct_username = "admin"
correct_password = "1234"

# Maximum number of attempts
attempts = 0

while attempts < 3:
    # Get user input
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    # Check credentials
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break  # Exit loop if correct
    else:
        print("Invalid username or password. Try again.\n")
        attempts += 1
else:
    # Runs only if the loop was NOT broken
    print("Access Denied. Too many failed attempts.")
