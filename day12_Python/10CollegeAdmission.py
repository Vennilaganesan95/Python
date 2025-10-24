# ===== College Admission System =====

# ===== Person Class =====
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __repr__(self):
        return f"Person({self.name}, Age: {self.age}, Gender: {self.gender})"


# ===== Department Class =====
class Department:
    def __init__(self, name):
        self.name = name
        self.students = []  # Aggregation: department has students

    def add_student(self, student):
        self.students.append(student)
        print(f"{student.name} allocated to {self.name} department.")

    def __repr__(self):
        return f"Department({self.name})"


# ===== AdmissionForm Class =====
class AdmissionForm:
    def __init__(self, student, documents):
        self.student = student
        self.documents = documents

    def verify_documents(self):
        # Simple verification: all required docs present
        required_docs = ["ID Proof", "Marksheet"]
        missing_docs = [doc for doc in required_docs if doc not in self.documents]
        if missing_docs:
            print(f"Verification failed. Missing documents: {missing_docs}")
            return False
        print(f"All documents verified for {self.student.name}")
        return True


# ===== Student Class =====
class Student(Person):
    def __init__(self, name, age, gender):
        super().__init__(name, age, gender)  # Call parent constructor
        self.department = None

    def allocate_department(self, department):
        self.department = department  # Aggregation
        department.add_student(self)

    def __repr__(self):
        dept_name = self.department.name if self.department else "Not Allocated"
        return f"Student({self.name}, Dept: {dept_name})"


# ===== Example Usage =====

# Create Departments
dept_cs = Department("Computer Science")
dept_ee = Department("Electrical Engineering")

# Create Students
student1 = Student("Alex", 18, "Male")
student2 = Student("Liam", 19, "Male")

# Admission Forms with documents
form1 = AdmissionForm(student1, ["ID Proof", "Marksheet"])
form2 = AdmissionForm(student2, ["ID Proof"])  # Missing Marksheet

# Verify and allocate
if form1.verify_documents():
    student1.allocate_department(dept_cs)

if form2.verify_documents():
    student2.allocate_department(dept_ee)

# Print student info
print(student1)
print(student2)

# Print department info
print(dept_cs.students)
print(dept_ee.students)
