# Q37: Write a program to read a file and display only those lines that start with a particular character.

file_name = "line_start_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python is easy.\nJava is popular.\nProgramming is fun.\n")
except FileExistsError:
    pass

character = input("Enter starting character: ")

if len(character) == 1:
    with open(file_name, "r") as file:
        for line in file:
            if line.lstrip().lower().startswith(character.lower()):
                print(line, end="")
else:
    print("Please enter exactly one character.")
