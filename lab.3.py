import math

# Function to repeat key
def repeat_key(text, key):
    key = key.upper()
    return (key * (len(text)//len(key) + 1))[:len(text)]

# Encryption
def encrypt(text, key):
    text = text.upper().replace(" ", "")
    key = repeat_key(text, key)
    cipher = ""
    for p, k in zip(text, key):
        cipher += chr((ord(p)-65 + ord(k)-65) % 26 + 65)
    return cipher

# Decryption
def decrypt(cipher, key):
    key = repeat_key(cipher, key)
    plain = ""
    for c, k in zip(cipher, key):
        plain += chr((ord(c)-65 - (ord(k)-65)) % 26 + 65)
    return plain

# Basic Kasiski (find repeated 3-letter sequences)
def kasiski(cipher):
    seq_pos = {}
    for i in range(len(cipher)-2):
        seq = cipher[i:i+3]
        if seq in seq_pos:
            distance = i - seq_pos[seq]
            print("Repeated:", seq, " Distance:", distance)
            print("Estimated Key Length:", distance)
            return
        else:
            seq_pos[seq] = i
    print("No repeated sequence found")

# Main
text = input("Enter plaintext: ")
key = input("Enter keyword: ")

cipher = encrypt(text, key)
print("Ciphertext:", cipher)

plain = decrypt(cipher, key)
print("Decrypted Text:", plain)

print("\nKasiski Analysis:")
kasiski(cipher)
