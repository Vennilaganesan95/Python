"""
Simple Encryption App
- Encrypts text by shifting each character's Unicode code by +1
- Uses ord(), chr(), slicing, and list join
"""

def encrypt(text):
    encrypted_chars = []
    for ch in text:
        # Only shift letters and digits; leave spaces/punctuation as-is
        if ch.isalpha() or ch.isdigit():
            encrypted_chars.append(chr(ord(ch) + 1))
        else:
            encrypted_chars.append(ch)
    return "".join(encrypted_chars)

def decrypt(text):
    decrypted_chars = []
    for ch in text:
        if ch.isalpha() or ch.isdigit():
            decrypted_chars.append(chr(ord(ch) - 1))
        else:
            decrypted_chars.append(ch)
    return "".join(decrypted_chars)

# Main program
if __name__ == "__main__":
    original_text = input("Enter text to encrypt: ")
    encrypted_text = encrypt(original_text)
    decrypted_text = decrypt(encrypted_text)

    print(f"\nOriginal : {original_text}")
    print(f"Encrypted: {encrypted_text}")
    print(f"Decrypted: {decrypted_text}")
