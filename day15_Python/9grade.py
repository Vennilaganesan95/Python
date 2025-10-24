# Function to recursively accept valid grades
def input_grade(valid_count=0):
    try:
        grade_input = input("Enter grade (0-100) or 'done' to finish: ")
        
        if grade_input.lower() == "done":
            return valid_count
        
        grade = float(grade_input)  # May raise ValueError
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")
        
        print(f"Accepted grade: {grade}")
        valid_count += 1
        
        # Recursive call for next input
        return input_grade(valid_count)
    
    except ValueError as ve:
        print(f"Invalid input: {ve}. Please try again.")
        return input_grade(valid_count)
    
    finally:
        print(f"Current valid entries: {valid_count}")

# Run grade input system
if __name__ == "__main__":
    total_valid = input_grade()
    print(f"\nTotal valid grades entered: {total_valid}")
