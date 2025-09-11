"""
Text Analyzer
- Counts words, characters, spaces
- Counts vowels, digits, uppercase, lowercase
"""

def text_analyzer(text):
    # Clean text for word count
    words = text.split()
    word_count = len(words)
    
    char_count = len(text)
    space_count = text.count(" ")

    vowels = "aeiouAEIOU"
    vowel_count = sum(1 for ch in text if ch in vowels)

    digit_count = sum(1 for ch in text if ch.isdigit())
    uppercase_count = sum(1 for ch in text if ch.isalpha() and ch.isupper())
    lowercase_count = sum(1 for ch in text if ch.isalpha() and ch.islower())

    # Display results
    print("📊 Text Analysis Results:")
    print(f"Words       : {word_count}")
    print(f"Characters  : {char_count}")
    print(f"Spaces      : {space_count}")
    print(f"Vowels      : {vowel_count}")
    print(f"Digits      : {digit_count}")
    print(f"Uppercase   : {uppercase_count}")
    print(f"Lowercase   : {lowercase_count}")


# Main Program
if __name__ == "__main__":
    paragraph = input("Enter a paragraph: ")
    text_analyzer(paragraph)
