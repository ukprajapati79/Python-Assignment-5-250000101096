# Q24: Write a program to demonstrate opening a file in read and write mode (r+).

file_name = "rplus_mode.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python file handling")
except FileExistsError:
    pass

with open(file_name, "r+") as file:
    print("Original content:", file.read())
    file.seek(0)
    file.write("Learning")

with open(file_name, "r") as file:
    print("Updated content:", file.read())
