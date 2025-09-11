# Employee Salary Manager

employees = ["Alice", "Bob", "Charlie", "David", "Eva"]
salaries = []  # store salaries

# Step 1: Store salaries
print("💼 Enter salaries for employees:")
for emp in employees:
    salary = float(input(f"Enter salary for {emp}: "))
    salaries.append(salary)

while True:
    print("\n--- Employee Salary Manager ---")
    print("1. Update Employee Salary")
    print("2. View Total & Average Salary")
    print("3. Filter Salaries Above Threshold")
    print("4. View All Salaries")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":  # Update salary
        for i, emp in enumerate(employees, start=1):
            print(f"{i}. {emp} - {salaries[i-1]}")
        try:
            index = int(input("Enter employee number to update salary: ")) - 1
            new_salary = float(input(f"Enter new salary for {employees[index]}: "))
            salaries[index] = new_salary
            print(f"✅ Salary for {employees[index]} updated to {new_salary}.")
        except (ValueError, IndexError):
            print("⚠ Invalid selection.")

    elif choice == "2":  # Total & Average
        total = sum(salaries)
        avg = total / len(salaries)
        print(f"💰 Total Payroll: {total}")
        print(f"📊 Average Salary: {avg:.2f}")

    elif choice == "3":  # Filter above threshold
        threshold = float(input("Enter salary threshold: "))
        above_threshold = [employees[i] for i, sal in enumerate(salaries) if sal > threshold]
        if above_threshold:
            print("🏆 Employees with salary above threshold:")
            for name in above_threshold:
                print("-", name)
        else:
            print("❌ No employees above threshold.")

    elif choice == "4":  # View all
        print("\n📋 Employee Salaries:")
        for emp, sal in zip(employees, salaries):
            print(f"{emp} - {sal}")

    elif choice == "5":  # Exit
        print("👋 Exiting Employee Salary Manager.")
        break

    else:
        print("⚠ Invalid choice. Please select 1-5.")
