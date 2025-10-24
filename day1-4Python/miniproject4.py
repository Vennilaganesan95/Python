# Basic Portfolio Console App

# -------------------------------
# Print the top border
# -------------------------------
print("*" * 50)  # Prints 50 asterisk characters

# -------------------------------
# Title and separator
# -------------------------------
print("\t\tMy Portfolio")  # \t adds tabs for center alignment
print("-" * 50)  # Separator line using hyphens

# -------------------------------
# Personal Information Section
# -------------------------------
name = "Vennila Ganesan"
age = 23
experience = "2 years in Python and Data Analytics"
skills = ["Python", "SQL", "Power BI", "Excel", "Data Visualization"]

# Print name using f-string with newline
print(f"\nName:\t\t{name}")  # \t aligns the labels
print(f"Age:\t\t{age}")  # Age line
print(f"Experience:\t{experience}")  # Experience line

# -------------------------------
# Skillset (Printed line by line)
# -------------------------------
print("\nSkills:\t\t")  # Heading for skills
for item in skills:
    print(f"\t\t- {item}")  # Indent each skill with a tab and dash

# -------------------------------
# Print the bottom border
# -------------------------------
print("\n" + "*" * 50)  # Ending border

