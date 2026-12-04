# Q9: Write a program to display only those lines of a file that contain a particular word.

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python is useful.\nI am learning Python.\nFile handling is interesting.\n")
except FileExistsError:
    pass

word = input("Enter word to search: ")

with open(file_name, "r") as file:
    for line in file:
        if word.lower() in line.lower():
            print(line, end="")
