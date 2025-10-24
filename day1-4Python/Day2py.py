# Personalized Greeting System

# Get user's name and time of day
name = input("Enter your name: ")
time_of_day = input("Enter time of day (morning/afternoon/evening): ")

# Capitalize the name and time for a cleaner output
name = name.strip().title()
time_of_day = time_of_day.strip().lower()

# Create and display the greeting
print(f"Good {time_of_day}, {name}!")
