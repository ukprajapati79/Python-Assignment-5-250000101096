# Q32: Write a program to count the number of uppercase and lowercase letters in a file.

file_name = "case_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python Programming")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    content = file.read()

upper = 0
lower = 0

for character in content:
    if character.isupper():
        upper += 1
    elif character.islower():
        lower += 1

print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
