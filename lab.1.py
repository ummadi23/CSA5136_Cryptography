# Caesar Cipher (Short Version)

text = input("Enter text: ")
key = int(input("Enter key (0-25): "))

# Encryption
encrypted = ""
for ch in text:
    if ch.isalpha():
        encrypted += chr((ord(ch.upper()) - 65 + key) % 26 + 65)
    else:
        encrypted += ch

print("Encrypted Text:", encrypted)

# Decryption
decrypted = ""
for ch in encrypted:
    if ch.isalpha():
        decrypted += chr((ord(ch) - 65 - key) % 26 + 65)
    else:
        decrypted += ch

print("Decrypted Text:", decrypted)

# Brute Force
print("\nBrute Force Results:")
for k in range(1, 26):
    temp = ""
    for ch in encrypted:
        if ch.isalpha():
            temp += chr((ord(ch) - 65 - k) % 26 + 65)
        else:
            temp += ch
    print("Key", k, ":", temp)
