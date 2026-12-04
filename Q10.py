# Q10: Write a program to display the contents of a file in reverse order of lines.

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("First line\nSecond line\nThird line\n")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    lines = file.readlines()

for line in reversed(lines):
    print(line, end="")
