# English to Tamil dictionary
translator = {
    "hello": "வணக்கம்",
    "thank you": "நன்றி",
    "water": "தண்ணீர்",
    "food": "உணவு",
}

# Add or update a translation
def add_update_translation(english, tamil):
    if english in translator:
        print(f"Updated translation for '{english}': {translator[english]} -> {tamil}")
    else:
        print(f"Added translation: {english} -> {tamil}")
    translator[english] = tamil

# Delete a translation
def delete_translation(english):
    if english in translator:
        removed = translator.pop(english)
        print(f"Deleted translation for '{english}': {removed}")
    else:
        print(f"Translation for '{english}' not found.")

# Search Tamil word using .get()
def translate_to_tamil(english):
    tamil = translator.get(english)
    if tamil:
        print(f"'{english}' in Tamil is '{tamil}'")
    else:
        print(f"No Tamil translation found for '{english}'")

# Reverse translation: Tamil to English
def reverse_dictionary():
    reversed_dict = {tamil: eng for eng, tamil in translator.items()}
    return reversed_dict

# Check availability
def check_word_availability(english):
    if english in translator:
        print(f"Translation available for '{english}'")
    else:
        print(f"No translation found for '{english}'")

# Example usage
add_update_translation("friend", "நண்பர்")
add_update_translation("hello", "ஹலோ")  # Update existing

delete_translation("water")
translate_to_tamil("food")
translate_to_tamil("water")  # Not found

check_word_availability("thank you")
check_word_availability("coffee")

print("\nReverse Dictionary (Tamil to English):")
rev_dict = reverse_dictionary()
for tamil, english in rev_dict.items():
    print(f"{tamil} -> {english}")
