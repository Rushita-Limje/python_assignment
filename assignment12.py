# String Statistics Program

# Taking input
text = input("Enter a string: ")

vowels = 0
consonants = 0
spaces = 0
lowercase = 0

# Processing each character
for ch in text:
    if ch in "aeiouAEIOU":
        vowels += 1
    elif ch.isalpha():
        consonants += 1

    if ch == " ":
        spaces += 1

    if ch.islower():
        lowercase += 1

# Output
print("\nNumber of vowels:", vowels)
print("Number of consonants:", consonants)
print("Number of spaces:", spaces)
print("Number of lowercase letters:", lowercase)