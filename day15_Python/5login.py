import time

# Custom exception for login failures
class LoginFailedError(Exception):
    def __init__(self, attempts):
        super().__init__(f"Login failed after {attempts} attempts.")

# Function to log failed login attempts
def log_failed_attempt(username, error):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open("login_attempts.log", "a") as f:
        f.write(f"{timestamp} | Username: {username} | {type(error).__name__}: {error}\n")

# Login system
def login_system():
    # Example credentials
    correct_username = "admin"
    correct_password = "password123"
    
    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        try:
            username = input("Enter username: ")
            password = input("Enter password: ")

            # Input validation
            if not isinstance(username, str) or not isinstance(password, str):
                raise TypeError("Username and password must be strings.")

            # Check credentials
            if username == correct_username and password == correct_password:
                print("Login successful!")
                break
            else:
                attempts += 1
                raise ValueError(f"Invalid credentials. Attempt {attempts}/{max_attempts}")

        except (TypeError, ValueError) as e:
            print(f"Error: {e}")
            log_failed_attempt(username, e)
    else:
        # After exceeding max attempts, raise custom exception
        error = LoginFailedError(attempts)
        print(f"Error: {error}")
        log_failed_attempt(username, error)

# Run login system
if __name__ == "__main__":
    login_system()
