import random

# Function to run a single quiz question
def quiz_question(question, correct_answer, *options):
    score = 0

    # Nested function to shuffle options
    def shuffled_options():
        opts = list(options) + [correct_answer]
        random.shuffle(opts)
        return opts

    opts = shuffled_options()

    print(f"\n{question}")
    for i, option in enumerate(opts, 1):
        print(f"{i}. {option}")

    # Get user input and validate
    try:
        choice = int(input("Enter option number: "))
        if choice < 1 or choice > len(opts):
            print("Invalid choice. Try again.")
            return quiz_question(question, correct_answer, *options)  # recursion on invalid input
    except ValueError:
        print("Please enter a number.")
        return quiz_question(question, correct_answer, *options)  # recursion on invalid input

    # Check answer
    if opts[choice - 1] == correct_answer:
        print("Correct!")
        score = 1
    else:
        print("Wrong! Try again.")
        return quiz_question(question, correct_answer, *options)  # recursion on wrong answer

    return score


# Function to run the quiz
def run_quiz():
    questions = [
        ("What is the capital of France?", "Paris", "London", "Berlin", "Madrid"),
        ("Which planet is known as the Red Planet?", "Mars", "Venus", "Jupiter", "Saturn"),
        ("What is 5 + 7?", "12", "10", "11", "13")
    ]

    total_score = 0
    for q in questions:
        total_score += quiz_question(*q)

    print(f"\nYour final score is {total_score} out of {len(questions)}.")


# Start the quiz
run_quiz()
