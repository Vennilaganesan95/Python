# Function to log file errors
def log_file_error(error, filename):
    with open("file_errors.log", "a") as f:
        f.write(f"File: {filename} | {type(error).__name__}: {error}\n")

# Function to securely read a file
def secure_file_reader():
    filename = input("Enter the filename to read: ")
    file = None
    try:
        # Outer try: attempt to open the file
        try:
            file = open(filename, "r")  # may raise FileNotFoundError or PermissionError
        except FileNotFoundError as fnf:
            print(f"Error: File '{filename}' not found.")
            log_file_error(fnf, filename)
            return
        except PermissionError as pe:
            print(f"Error: Permission denied for file '{filename}'.")
            log_file_error(pe, filename)
            return
        
        # Inner try: attempt to read the file
        try:
            content = file.read()
        except Exception as e:
            print(f"Error reading file '{filename}': {e}")
            log_file_error(e, filename)
        else:
            print(f"\nContents of '{filename}':\n")
            print(content)
        finally:
            print(f"Finished reading attempt for '{filename}'.")

    finally:
        if file:
            file.close()
            print(f"File '{filename}' has been closed.")

# Run the secure file reader
if __name__ == "__main__":
    secure_file_reader()
