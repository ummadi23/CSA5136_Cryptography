import random
import string
import time
import math

# --------- Caesar Cipher ----------
def caesar(text, key):
    result = ""
    for ch in text:
        result += chr((ord(ch)-65 + key) % 26 + 65)
    return result

# --------- Monoalphabetic ----------
def mono(text):
    letters = list(string.ascii_uppercase)
    shuffled = letters.copy()
    random.shuffle(shuffled)
    key = dict(zip(letters, shuffled))
    return "".join(key[ch] for ch in text)

# --------- Vigenere ----------
def vigenere(text, key):
    key = (key * (len(text)//len(key)+1))[:len(text)]
    result = ""
    for p, k in zip(text, key):
        result += chr((ord(p)-65 + ord(k)-65) % 26 + 65)
    return result

# --------- Hill Cipher (Fixed Key) ----------
def hill(text):
    a,b,c,d = 3,3,2,5   # valid key
    if len(text)%2 != 0:
        text += "X"
    result = ""
    for i in range(0,len(text),2):
        p1 = ord(text[i])-65
        p2 = ord(text[i+1])-65
        c1 = (a*p1 + b*p2) % 26
        c2 = (c*p1 + d*p2) % 26
        result += chr(c1+65)+chr(c2+65)
    return result

# --------- Frequency Count ----------
def frequency(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch,0)+1
    return freq

# --------- Main ----------
text = input("Enter Plaintext: ").upper().replace(" ","")

# Caesar
start = time.time()
c1 = caesar(text,3)
t1 = time.time()-start

# Mono
start = time.time()
c2 = mono(text)
t2 = time.time()-start

# Vigenere
start = time.time()
c3 = vigenere(text,"KEY")
t3 = time.time()-start

# Hill
start = time.time()
c4 = hill(text)
t4 = time.time()-start

# Display Table
print("\nComparative Analysis")
print("---------------------------------------------------------------")
print("Cipher        Ciphertext        Time")
print("---------------------------------------------------------------")
print("Caesar     ", c1, "   ", round(t1,6))
print("Mono       ", c2, "   ", round(t2,6))
print("Vigenere   ", c3, "   ", round(t3,6))
print("Hill       ", c4, "   ", round(t4,6))
print("---------------------------------------------------------------")
