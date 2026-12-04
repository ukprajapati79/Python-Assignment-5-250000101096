# Q1: Write a Python program to open an existing text file in read mode and display its contents.

file_name = "sample.txt"

# Create a sample file if it does not exist.
try:
    with open(file_name, "x") as file:
        file.write("Welcome to Python file handling.\n")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    content = file.read()
    print(content)
