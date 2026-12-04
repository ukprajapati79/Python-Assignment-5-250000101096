# Q28: Write a program to change the file pointer position using seek().

file_name = "seek_demo.txt"

with open(file_name, "w") as file:
    file.write("Python Programming")

with open(file_name, "r") as file:
    print("First five characters:", file.read(5))
    file.seek(0)
    print("After moving to beginning:", file.read())
