from abc import ABC, abstractmethod

# ---------------- Base Person Class ----------------
class Person(ABC):
    def __init__(self, name, pid):
        self.name = name
        self.__pid = pid   # Encapsulation (private ID)

    @property
    def pid(self):
        return self.__pid

    @abstractmethod
    def get_role(self):
        pass

    def __str__(self):
        return f"{self.get_role()}: {self.name} (ID: {self.__pid})"


# ---------------- Student Class ----------------
class Student(Person):
    _registry = []   # keeps all students (class-level data)

    def __init__(self, name, student_id):
        super().__init__(name, student_id)
        self.__subjects = {}   # private: subject -> marks
        Student._registry.append(self)

    def add_subject(self, subject):
        self.__subjects[subject.name] = None

    def update_marks(self, subject, marks):
        if subject.name in self.__subjects:
            self.__subjects[subject.name] = marks
        else:
            print(f"{subject.name} not registered for {self.name}")

    def get_marks(self):
        return self.__subjects.copy()

    def get_role(self):
        return "Student"

    @classmethod
    def all_students(cls):
        return cls._registry


# ---------------- Teacher Class ----------------
class Teacher(Person):
    _registry = []

    def __init__(self, name, teacher_id, subject):
        super().__init__(name, teacher_id)
        self.subject = subject
        Teacher._registry.append(self)

    def update_student_marks(self, student, marks):
        student.update_marks(self.subject, marks)

    def get_role(self):
        return "Teacher"

    @classmethod
    def all_teachers(cls):
        return cls._registry


# ---------------- Subject Class ----------------
class Subject:
    def __init__(self, name, grading_system="percentage"):
        self.name = name
        self.grading_system = grading_system

    def __str__(self):
        return f"Subject: {self.name} ({self.grading_system})"


# ---------------- Report Card Class ----------------
class ReportCard:
    def __init__(self, student):
        self.student = student

    def generate(self):
        marks = self.student.get_marks()
        print(f"\n=== Report Card for {self.student.name} ===")
        for subject, score in marks.items():
            if score is None:
                print(f"{subject}: Not Graded")
            else:
                grade = self._calculate_grade(subject, score)
                print(f"{subject}: {score} → {grade}")

    # Polymorphism: grading based on system
    def _calculate_grade(self, subject, score):
        # Example: 2 grading systems
        if "Math" in subject:  # For demo: Math uses letter grades
            if score >= 90: return "A"
            elif score >= 75: return "B"
            elif score >= 50: return "C"
            else: return "F"
        else:  # Default percentage
            return f"{score}%"

    def __str__(self):
        return f"ReportCard({self.student.name})"


# ---------------- Demo ----------------
if __name__ == "__main__":
    # Subjects
    math = Subject("Math", "letter grade")
    science = Subject("Science", "percentage")

    # Students
    s1 = Student("Alice", "S001")
    s2 = Student("Bob", "S002")

    # Add subjects
    s1.add_subject(math)
    s1.add_subject(science)
    s2.add_subject(math)

    # Teachers
    t1 = Teacher("Mr. Smith", "T001", math)
    t2 = Teacher("Dr. Lee", "T002", science)

    # Teachers assign marks
    t1.update_student_marks(s1, 88)
    t2.update_student_marks(s1, 92)
    t1.update_student_marks(s2, 45)

    # Generate report cards
    ReportCard(s1).generate()
    ReportCard(s2).generate()
