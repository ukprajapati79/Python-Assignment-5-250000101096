# Q4: Write a program to read a file line by line using the readline() function.

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("First line\nSecond line\nThird line\n")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
