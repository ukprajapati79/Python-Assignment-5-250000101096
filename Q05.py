# Q5: Write a program to read all lines of a file using the readlines() function. <PARSED TEXT FOR PAGE: 7 / 8>

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Apple\nBanana\nMango\n")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    lines = file.readlines()

print(lines)
