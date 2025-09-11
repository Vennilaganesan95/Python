"""
Text Reverser & Palindrome Checker
- Reverse a string
- Check if it is a palindrome (case and space insensitive)
"""

def reverse_text(text):
    return text[::-1]

def is_palindrome(text):
    # Normalize: lowercase and remove spaces
    clean_text = text.lower().strip().replace(" ", "")
    return clean_text == clean_text[::-1]

# Main program
if __name__ == "__main__":
    user_input = input("Enter text: ")

    reversed_text = reverse_text(user_input)
    palindrome_status = is_palindrome(user_input)

    print(f"\nOriginal : {user_input}")
    print(f"Reversed : {reversed_text}")
    print(f"Palindrome: {'✅ Yes' if palindrome_status else '❌ No'}")
