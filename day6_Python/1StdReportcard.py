# Global variable for grading scale
grading_scale = {
    'A+': 90,
    'A': 80,
    'B+': 70,
    'B': 60,
    'C': 50,
    'F': 0
}

# Function to calculate average using *args
def calculate_average(*marks):
    return sum(marks) / len(marks) if marks else 0

# Function to assign grade based on average
def assign_grade(avg):
    global grading_scale  # explicitly using the global grading scale
    for grade, cutoff in grading_scale.items():
        if avg >= cutoff:
            return grade
    return 'F'

# Main function using **kwargs for subjects and marks
def generate_report_card(name, **subjects):
    # Lambda to format marks
    format_mark = lambda m: f"{m:.1f}"
    
    print("\n===== STUDENT REPORT CARD =====")
    print(f"Name       : {name}")
    print("-------------------------------")
    
    total_marks = []
    for subject, mark in subjects.items():
        print(f"{subject:<12}: {format_mark(mark)}")
        total_marks.append(mark)
    
    avg = calculate_average(*total_marks)
    grade = assign_grade(avg)
    
    print("-------------------------------")
    print(f"Average    : {avg:.2f}")
    print(f"Grade      : {grade}")
    print("===============================\n")

# Example usage
generate_report_card(
    "John Doe",
    Math=85,
    Science=92,
    English=78,
    History=88
)
