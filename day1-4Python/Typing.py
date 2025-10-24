# Typing Speed Estimator

# Ask the user to type a sentence
sentence = input("Type the following sentence: \n\"The quick brown fox jumps over the lazy dog\"\n\nYour input: ")

# Input time taken in minutes (or you can fix it)
time_taken = float(input("Enter the time you took to type (in minutes): "))

# Calculate total characters (excluding spaces if desired)
character_count = len(sentence)

# Calculate typing speed in characters per minute (CPM)
cpm = character_count / time_taken

# Display variable types
print("\nData types of variables:")
print(f"Sentence: {type(sentence)}")
print(f"Time taken: {type(time_taken)}")
print(f"Character count: {type(character_count)}")
print(f"CPM (speed): {type(cpm)}")

# Display result
print(f"\nYou typed {character_count} characters in {time_taken} minutes.")
print(f"Typing Speed: {cpm:.2f} characters per minute (CPM)")
