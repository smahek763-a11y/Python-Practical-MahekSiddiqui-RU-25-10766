
import string

print("===== TEXT FORENSICS & PASSWORD POLICY AUDITOR =====")

# Accept paragraph
paragraph = input("Enter a multi-word paragraph: ")

# Word and sentence count
words = paragraph.split()
word_count = len(words)

sentence_count = 0
for ch in paragraph:
    if ch in ".!?":
        sentence_count += 1

print("\n----- TEXT ANALYSIS -----")
print("Word Count:", word_count)
print("Sentence Count:", sentence_count)
print("Character Count:", len(paragraph))

# Character breakdown
upper = 0
lower = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase Characters:", upper)
print("Lowercase Characters:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
print("\nPalindrome Words:")
found = False

for word in words:
    clean = word.strip(string.punctuation)

    if len(clean) > 1 and clean.lower() == clean[::-1].lower():
        print(clean)
        found = True

if not found:
    print("No palindrome words found.")

# Reverse each word
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

print()

# Mask email and phone numbers
print("\nMasked Preview:")

masked_words = []

for word in words:
    clean = word.strip(string.punctuation)

    if "@" in clean and "." in clean:
        parts = clean.split("@", 1)
        username = parts[0]

        if len(username) > 1:
            masked = username[0] + "*" * (len(username) - 1)
        else:
            masked = "*"

        masked_word = masked + "@" + parts[1]
        word = word.replace(clean, masked_word)

    elif clean.isdigit() and len(clean) >= 10:
        masked = "*" * (len(clean) - 4) + clean[-4:]
        word = word.replace(clean, masked)

    masked_words.append(word)

print(" ".join(masked_words))

# Password validation
password = input("\nEnter candidate password: ")

length_rule = len(password) >= 10
uppercase_rule = any(ch.isupper() for ch in password)
lowercase_rule = any(ch.islower() for ch in password)
digit_rule = any(ch.isdigit() for ch in password)
symbol_rule = any(not ch.isalnum() and not ch.isspace()
                  for ch in password)
space_rule = " " not in password

print("\n----- PASSWORD SECURITY REPORT -----")

rules = [
    length_rule,
    uppercase_rule and lowercase_rule,
    digit_rule,
    symbol_rule,
    space_rule
]

rule_names = [
    "Length >= 10",
    "Mixed Uppercase and Lowercase",
    "Contains Digit",
    "Contains Special Symbol",
    "No Spaces"
]

score = 0

for i in range(5):
    if rules[i]:
        print(rule_names[i], ": PASS")
        score += 1
    else:
        print(rule_names[i], ": FAIL")

print("\nPassword Strength Score:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Moderate Password")
else:
    print("Weak Password")
