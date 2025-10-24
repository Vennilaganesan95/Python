# Student Registration Form (CLI)

# Collecting student details from user input
name = input("Enter student's name: ")
age = int(input("Enter student's age: "))  # Convert age to integer
course = input("Enter course name: ")
city = input("Enter city: ")

# Displaying the data types of each variable
print("\nData types of the inputs:")
print(f"Name: {name} (Type: {type(name)})")
print(f"Age: {age} (Type: {type(age)})")
print(f"Course: {course} (Type: {type(course)})")
print(f"City: {city} (Type: {type(city)})")

# Confirmation message using f-string
print(f"\nRegistration Successful! \nStudent {name}, aged {age}, has been registered for the {course} course in {city}.")
