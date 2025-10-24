# Quiz structure: {question: {"options": [...], "answer": ...}}
quiz = {
    "What is the capital of France?": {
        "options": ["Paris", "London", "Rome", "Berlin"],
        "answer": "Paris",
    },
    "What is 2 + 2?": {
        "options": ["3", "4", "5", "6"],
        "answer": "4",
    },
    "Who wrote 'Hamlet'?": {
        "options": ["Shakespeare", "Tolstoy", "Hemingway", "Dickens"],
        "answer": "Shakespeare",
    },
}

correct = 0
wrong = 0

for question, data in quiz.items():
    print("\n" + question)
    for idx, option in enumerate(data["options"], 1):
        print(f"{idx}. {option}")
    
    # Accept user input and validate
    while True:
        try:
            choice = int(input("Enter your choice (1-4): "))
            if 1 <= choice <= len(data["options"]):
                break
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a number.")

    selected_option = data["options"][choice - 1]
    
    # Check answer and update score
    if selected_option == data["answer"]:
        correct += 1
    else:
        wrong += 1

# Result summary using comprehension
results = {"correct": correct, "wrong": wrong}
print(f"\nQuiz completed! Correct: {correct}, Wrong: {wrong}, Score: {correct}/{len(quiz)}")
