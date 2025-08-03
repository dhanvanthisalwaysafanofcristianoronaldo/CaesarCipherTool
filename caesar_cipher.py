def encrypt(text, shift):
    """
    Encrypts text using Caesar Cipher with the given shift value.
    """
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            # Shift character and wrap around the alphabet if needed
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    """
    Decrypts Caesar Cipher text using the reverse shift.
    """
    return encrypt(text, -shift)

def main():
    print("=== Caesar Cipher Encryption Tool ===")
    user_text = input("Enter the text: ")
    shift_value = int(input("Enter the shift value (0-25): "))

    encrypted = encrypt(user_text, shift_value)
    decrypted = decrypt(encrypted, shift_value)

    print(f"\nEncrypted Text: {encrypted}")
    print(f"Decrypted Text: {decrypted}")

if __name__ == "__main__":
    main()
