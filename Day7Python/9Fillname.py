"""
Filename Cleaner Tool
- Removes or replaces invalid filename characters
- Uses .replace(), .strip(), and conditionals
"""

INVALID_CHARS = ['*', '?', '/', '\\', ':', '"', '<', '>', '|']

def clean_filename(filename, replacement="_"):
    # Trim spaces
    cleaned = filename.strip()

    # Replace each invalid character
    for ch in INVALID_CHARS:
        if ch in cleaned:
            cleaned = cleaned.replace(ch, replacement)

    return cleaned

# Main program
if __name__ == "__main__":
    original = input("Enter a filename: ")
    
    # Check for invalid chars
    if any(ch in original for ch in INVALID_CHARS):
        print("⚠ Invalid characters detected. Cleaning filename...")
    
    cleaned = clean_filename(original)
    
    print(f"Original: {original}")
    print(f"Cleaned : {cleaned}")
