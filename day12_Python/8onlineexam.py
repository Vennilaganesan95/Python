from abc import ABC, abstractmethod

# ===== Abstract User Class =====
class User(ABC):
    def __init__(self, username):
        self.username = username

    @abstractmethod
    def role(self):
        pass


# ===== Admin Class =====
class Admin(User):
    def role(self):
        return "Admin"

    def add_exam(self, exam_portal, exam_name):
        exam = Exam(exam_name)
        exam_portal.exams.append(exam)
        print(f"Exam '{exam_name}' added.")
        return exam

    def add_question(self, exam, question_text, options, correct_option):
        exam.add_question(question_text, options, correct_option)
        print(f"Question added to exam '{exam.name}'.")


# ===== Student Class =====
class Student(User):
    def __init__(self, username):
        super().__init__(username)
        self._scores = {}  # Encapsulation: private data for scores

    def role(self):
        return "Student"

    def take_exam(self, exam):
        print(f"\n{self.username} is taking exam '{exam.name}'")
        score = 0
        for q in exam.questions:
            print(f"\n{q.question_text}")
            for idx, option in enumerate(q.options, 1):
                print(f"{idx}. {option}")
            # For demo, let's simulate a correct answer
            answer = q.correct_option  
            if answer == q.correct_option:
                score += 1
        self._scores[exam.name] = score
        print(f"{self.username} scored {score}/{len(exam.questions)}")

    def view_scores(self):
        print(f"\nScores for {self.username}:")
        for exam_name, score in self._scores.items():
            print(f"{exam_name}: {score}")


# ===== Question Class =====
class Question:
    def __init__(self, question_text, options, correct_option):
        self.question_text = question_text
        self.options = options
        self.correct_option = correct_option  # Private data for answers


# ===== Exam Class =====
class Exam:
    def __init__(self, name):
        self.name = name
        self.questions = []

    def add_question(self, question_text, options, correct_option):
        question = Question(question_text, options, correct_option)
        self.questions.append(question)


# ===== Exam Portal =====
class ExamPortal:
    def __init__(self):
        self.exams = []


# ===== Example Usage =====

# Create Exam Portal
portal = ExamPortal()

# Create Admin
admin1 = Admin("Alex_Admin")

# Admin adds exams and questions
exam1 = admin1.add_exam(portal, "Python Basics")
admin1.add_question(exam1, "What is the output of print(2+3)?", ["23", "5", "Error"], 2)
admin1.add_question(exam1, "Which keyword is used to define a function?", ["def", "fun", "function"], 1)

# Create Student
student1 = Student("Alex_Student")

# Student takes exam
student1.take_exam(exam1)

# View Scores
student1.view_scores()
