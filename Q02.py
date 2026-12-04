# Q2: Write a program to read the entire contents of a file using the read() function.

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python makes file handling simple.\n")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    print(file.read())
