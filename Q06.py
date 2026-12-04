# Q6: Write a program to count the total number of characters in a text file.

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python file handling")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    content = file.read()

print("Number of characters:", len(content))
