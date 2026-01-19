def caesar_cipher(text, shift, mode):
    result = ""

    for char in text:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')

            if mode == "encrypt":
                new_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            elif mode == "decrypt":
                new_char = chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)

            result += new_char
        else:
            result += char  

    return result


print("🔐 Caesar Cipher Program")
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))
choice = input("Choose (encrypt/decrypt): ").lower()

output = caesar_cipher(message, shift, choice)
print(f"Result: {output}")
