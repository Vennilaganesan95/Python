# Student Attendance Tracker

# Step 1: Initialize attendance list for a week
attendance = [
    ["Mon", "Absent"],
    ["Tue", "Absent"],
    ["Wed", "Absent"],
    ["Thu", "Absent"],
    ["Fri", "Absent"],
    ["Sat", "Absent"],
    ["Sun", "Absent"]
]

def display_attendance():
    print("\n📅 Attendance Record:")
    for day, status in attendance:
        print(f"{day}: {status}")

while True:
    print("\n--- Student Attendance Tracker ---")
    print("1. View Attendance")
    print("2. Modify Attendance Status")
    print("3. Show Total Present and Absent")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":  # View attendance
        display_attendance()

    elif choice == "2":  # Modify status
        display_attendance()
        day_to_modify = input("Enter day to modify (e.g. Mon): ").capitalize()
        valid_days = [day for day, _ in attendance]
        if day_to_modify in valid_days:
            status = input("Enter status (Present/Absent): ").capitalize()
            if status in ["Present", "Absent"]:
                for day_status in attendance:
                    if day_status[0] == day_to_modify:
                        day_status[1] = status
                        print(f"✅ Updated {day_to_modify} to {status}.")
                        break
            else:
                print("⚠ Invalid status. Use 'Present' or 'Absent'.")
        else:
            print("⚠ Invalid day entered.")

    elif choice == "3":  # Show totals
        present_count = sum(1 for _, status in attendance if status == "Present")
        absent_count = sum(1 for _, status in attendance if status == "Absent")
        print(f"\n✔ Total Present Days: {present_count}")
        print(f"✘ Total Absent Days: {absent_count}")

    elif choice == "4":  # Exit
        print("👋 Exiting Student Attendance Tracker.")
        break

    else:
        print("⚠ Invalid choice. Please select 1-4.")
