import random
import string

# Generate random substitution key
letters = list(string.ascii_uppercase)
shuffled = letters.copy()
random.shuffle(shuffled)

key = dict(zip(letters, shuffled))

print("Substitution Key:")
for k in key:
    print(k, "->", key[k], end="  ")

# Input paragraph
text = input("\n\nEnter paragraph: ").upper()

# Encryption
cipher = ""
for ch in text:
    if ch in key:
        cipher += key[ch]
    else:
        cipher += ch

print("\nEncrypted Text:\n", cipher)

# Frequency Analysis
freq = {}
for ch in cipher:
    if ch in string.ascii_uppercase:
        freq[ch] = freq.get(ch, 0) + 1

# Top 3 frequent letters
top3 = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:3]

print("\nTop 3 Most Frequent Letters:")
for letter, count in top3:
    print(letter, ":", count)
