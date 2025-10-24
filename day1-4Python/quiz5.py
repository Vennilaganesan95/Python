# List of questions and answers
questions = [
    {"question": "What is the capital of France?", "answer": "paris"},
    {"question": "What is 5 + 7?", "answer": "12"},
    {"question": "What color do you get by mixing red and white?", "answer": "pink"},
    {"question": "How many legs does a spider have?", "answer": "8"},
    {"question": "Which planet is known as the Red Planet?", "answer": "mars"}
]

# Score tracking
correct = 0
incorrect = 0
index = 0

# Loop through questions
while index < len(questions):
    q = questions[index]
    user_answer = input(f"Q{index + 1}: {q['question']} (Type 'exit' to quit): ").strip().lower()

    if user_answer == "exit":
        print("\n❗ Quiz exited early by user.")
        break

    if user_answer == q["answer"]:
        print("✅ Correct!\n")
        correct += 1
    else:
        print(f"❌ Wrong! The correct answer was: {q['answer']}\n")
        incorrect += 1

    index += 1

# Final results
print("📊 Quiz Summary:")
print(f"Correct Answers  : {correct}")
print(f"Incorrect Answers: {incorrect}")
print(f"Total Attempted  : {correct + incorrect}")
