# Define the set of vowels
all_vowels = {'a', 'e', 'i', 'o', 'u'}
vowels_found = set()

while len(vowels_found) < 5:
    char = input("Enter a character: ").lower()
    
    if len(char) != 1 or not char.isalpha():
        print("❌ Please enter a single alphabet character.\n")
        continue
    
    if char in all_vowels:
        vowels_found.add(char)
        print(f"✅ Vowel '{char}' found! Vowels so far: {vowels_found}\n")
    else:
        print(f"'{char}' is not a vowel.\n")

print("🎉 All vowels (a, e, i, o, u) found!")
