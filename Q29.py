# Q29: Write a program to read a file from a specified file pointer position.

file_name = "position_demo.txt"

with open(file_name, "w") as file:
    file.write("Python Programming")

with open(file_name, "r") as file:
    file.seek(7)
    print("Content from position 7:", file.read())
