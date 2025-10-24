# ===== File Encryption & Decryption Tool =====

import os

# ===== Functions =====

def encrypt_file(source_file, key=123):
    """Encrypt a file using a simple XOR cipher"""
    if not os.path.isfile(source_file):
        print(f"Error: Source file '{source_file}' does not exist.")
        return

    encrypted_file = os.path.splitext(source_file)[0] + "_encrypted.bin"

    try:
        with open(source_file, "rb") as f:
            data = f.read()

        encrypted_data = bytes([b ^ key for b in data])

        with open(encrypted_file, "wb") as f:
            f.write(encrypted_data)

        print(f"File encrypted successfully: {encrypted_file}")
    except Exception as e:
        print(f"Error encrypting file: {e}")

def decrypt_file(encrypted_file, key=123):
    """Decrypt a file encrypted with the same XOR cipher"""
    if not os.path.isfile(encrypted_file):
        print(f"Error: Encrypted file '{encrypted_file}' does not exist.")
        return

    decrypted_file = os.path.splitext(encrypted_file)[0] + "_decrypted.txt"

    try:
        with open(encrypted_file, "rb") as f:
            encrypted_data = f.read()

        decrypted_data = bytes([b ^ key for b in encrypted_data])

        with open(decrypted_file, "wb") as f:
            f.write(decrypted_data)

        print(f"File decrypted successfully: {decrypted_file}")
    except Exception as e:
        print(f"Error decrypting file: {e}")


# ===== Example Usage =====

# Encrypt a file
encrypt_file("example.txt")  # Provide your source file here

# Decrypt the file
decrypt_file("example_encrypted.bin")
