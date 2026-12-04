# Q33: Write a program to count the number of digits and special characters in a text file.

file_name = "characters_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python 3.12 is great!")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    content = file.read()

digits = 0
special = 0

for character in content:
    if character.isdigit():
        digits += 1
    elif not character.isalpha() and not character.isspace():
        special += 1

print("Digits:", digits)
print("Special characters:", special)
