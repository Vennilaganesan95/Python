"""
Chat Profanity Filter
- Replace bad words with ***
- Detect word boundaries using .split()
- Use .replace(), string comparison, and membership checks
"""

# List of bad words (lowercase)
BAD_WORDS = ["badword", "ugly", "stupid"]

def filter_message(message):
    words = message.split()
    filtered_words = []

    for word in words:
        # Check lowercase version without punctuation
        cleaned = word.lower().strip(".,!?")
        if cleaned in BAD_WORDS:
            # Replace entire word with ***
            filtered_words.append(word.replace(cleaned, "***"))
        else:
            filtered_words.append(word)

    return " ".join(filtered_words)

# Main program
if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Chat ended.")
            break
        clean_text = filter_message(user_input)
        print("Filtered:", clean_text)
