sentence = "Learning Python is fun"

vowels = "aeiou"
count = 0

for letter in sentence.lower():
    if letter in vowels:
        count += 1

print("Number of vowels:", count)
