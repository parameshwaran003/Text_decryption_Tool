# Text Decryption Tool using Caesar Cipher

def decrypt(text, key):
    result = ""

    for char in text:
        if char.isalpha():
            shift = key % 26

            if char.isupper():
                result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                result += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            result += char

    return result

print("=== Text Decryption Tool ===")

encrypted_text = input("Enter Encrypted Text: ")
key = int(input("Enter Key: "))

decrypted_text = decrypt(encrypted_text, key)

print("\nDecrypted Text:", decrypted_text)