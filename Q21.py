# Q21: Write a program to demonstrate opening a file in read mode (r).

file_name = "read_mode.txt"

try:
    with open(file_name, "x") as file:
        file.write("This file is opened in read mode.\n")
except FileExistsError:
    pass

file = open(file_name, "r")
print(file.read())
file.close()
