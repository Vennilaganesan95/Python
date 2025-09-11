# Student Marks Analyzer

# Step 1: Store marks for 5 subjects
marks = []
subjects = ["Math", "Science", "English", "History", "Computer"]

print("📚 Enter marks for 5 subjects:")
for subject in subjects:
    mark = float(input(f"Enter marks for {subject}: "))
    marks.append(mark)

while True:
    print("\n--- Student Marks Analyzer ---")
    print("1. Display Highest, Lowest, and Average Marks")
    print("2. Modify a Subject Mark")
    print("3. Show Grade")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        highest = max(marks)
        lowest = min(marks)
        average = sum(marks) / len(marks)
        print(f"🏆 Highest Marks: {highest}")
        print(f"📉 Lowest Marks: {lowest}")
        print(f"📊 Average Marks: {average:.2f}")

    elif choice == "2":
        for i, subject in enumerate(subjects, start=1):
            print(f"{i}. {subject} - {marks[i-1]}")
        subject_index = int(input("Enter subject number to modify: ")) - 1
        if 0 <= subject_index < len(marks):
            new_mark = float(input(f"Enter new marks for {subjects[subject_index]}: "))
            marks[subject_index] = new_mark
            print(f"✅ Marks for {subjects[subject_index]} updated to {new_mark}.")
        else:
            print("⚠ Invalid subject number.")

    elif choice == "3":
        average = sum(marks) / len(marks)
        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "F"
        print(f"🎓 Average: {average:.2f} → Grade: {grade}")

    elif choice == "4":
        print("👋 Exiting Student Marks Analyzer.")
        break

    else:
        print("⚠ Invalid choice. Please select a valid option.")
