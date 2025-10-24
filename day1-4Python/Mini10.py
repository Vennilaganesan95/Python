import sys  # Import the sys module to access system-specific parameters

# Print the installed Python version info
print("Python version info:", sys.version)

# Check if Python version is installed (just checking if sys.version exists)
if sys.version:
    print("All set!")  # Confirmation message if Python is installed properly
else:
    print("Python not detected. Please install Python.")
