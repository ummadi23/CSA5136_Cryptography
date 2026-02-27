import math

# Function to find modular inverse
def mod_inv(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

# Input key matrix
print("Enter 4 values for 2x2 key matrix:")
a = int(input())
b = int(input())
c = int(input())
d = int(input())

det = (a*d - b*c) % 26

# Check validity
if math.gcd(det, 26) != 1:
    print("Invalid Key Matrix")
    exit()

det_inv = mod_inv(det, 26)

# Inverse matrix
inv = [
    [( d * det_inv) % 26, (-b * det_inv) % 26],
    [(-c * det_inv) % 26, ( a * det_inv) % 26]
]

# Input plaintext
text = input("Enter plaintext: ").upper().replace(" ", "")
if len(text) % 2 != 0:
    text += "X"

# Encryption
cipher = ""
for i in range(0, len(text), 2):
    p1 = ord(text[i]) - 65
    p2 = ord(text[i+1]) - 65
    c1 = (a*p1 + b*p2) % 26
    c2 = (c*p1 + d*p2) % 26
    cipher += chr(c1 + 65) + chr(c2 + 65)

print("Ciphertext:", cipher)

# Decryption
plain = ""
for i in range(0, len(cipher), 2):
    c1 = ord(cipher[i]) - 65
    c2 = ord(cipher[i+1]) - 65
    p1 = (inv[0][0]*c1 + inv[0][1]*c2) % 26
    p2 = (inv[1][0]*c1 + inv[1][1]*c2) % 26
    plain += chr(p1 + 65) + chr(p2 + 65)

print("Decrypted Text:", plain)
