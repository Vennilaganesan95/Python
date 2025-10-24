# Custom exception for marks greater than 100
class InvalidMarkError(Exception):
    def __init__(self, mark):
        super().__init__(f"Invalid mark: {mark}. Marks cannot be greater than 100.")

# Function to log invalid student data
def log_invalid_student(error, student_name):
    with open("marksheet_errors.log", "a") as f:
        f.write(f"Student: {student_name} | {type(error).__name__}: {error}\n")

# Function to calculate grade based on average marks
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

# Function to generate marksheet for multiple students
def generate_marksheets():
    num_students = int(input("Enter number of students: "))
    
    for _ in range(num_students):
        try:
            student_name = input("\nEnter student name: ")
            num_subjects = int(input(f"Enter number of subjects for {student_name}: "))
            marks = []
            
            for i in range(num_subjects):
                mark = float(input(f"Enter marks for subject {i+1}: "))
                
                if mark < 0:
                    raise ValueError("Marks cannot be negative.")
                if mark > 100:
                    raise InvalidMarkError(mark)
                
                marks.append(mark)
        
        except (ValueError, InvalidMarkError) as e:
            print(f"Error for {student_name}: {e}. Skipping this student.")
            log_invalid_student(e, student_name)
        
        else:
            avg = sum(marks) / len(marks)
            grade = calculate_grade(avg)
            print(f"Marksheet for {student_name}:")
            print(f"  Marks: {marks}")
            print(f"  Average: {avg:.2f}")
            print(f"  Grade: {grade}")
        
        finally:
            print(f"Processing completed for {student_name}.")

# Run the marksheet generator
if __name__ == "__main__":
    generate_marksheets()
