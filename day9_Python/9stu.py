# List of student data: (name, (math, physics, chemistry))
students = [
    ("Alice", (85, 90, 78)),
    ("Bob", (75, 88, 92)),
    ("Charlie", (95, 85, 87))
]

print("Student Scores and Averages:\n")

for student in students:
    name, scores = student           # Unpack tuple
    math, physics, chemistry = scores  # Unpack subject scores
    
    average = sum(scores) / len(scores)  # Calculate average
    
    print(f"Name: {name}")
    print(f"Math: {math}, Physics: {physics}, Chemistry: {chemistry}")
    print(f"Average Marks: {average:.2f}")
    print("-" * 30)

# Trying to modify a tuple element will raise an error (uncomment to test)
# students[0][1][0] = 100  # This will raise TypeError due to immutability
