# Q3: Write a program to read only the first 10 characters from a file.

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python Programming")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    print("First 10 characters:", file.read(10))
