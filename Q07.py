# Q7: Write a program to count the total number of lines in a text file.

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("First line\nSecond line\nThird line\n")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    lines = file.readlines()

print("Number of lines:", len(lines))
