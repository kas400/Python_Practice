# Write a program that counts how many vowels are in a given string.
# Coding in Python is fun

str = "Coding in Python is fun"

vowels = ["a","e","i","o","u"]

sum = 0

for char in str.lower():
    if (char in vowels):
        sum += 1

print(f"there are {sum} number of vowels in the Sentence")


# this program made with help of Harry's Video