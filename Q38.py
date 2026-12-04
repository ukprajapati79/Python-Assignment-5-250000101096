# Q38: Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

source_file = "lowercase_source.txt"
destination_file = "uppercase_copy.txt"

try:
    with open(source_file, "x") as file:
        file.write("this is a sample text file.\n")
except FileExistsError:
    pass

with open(source_file, "r") as source:
    content = source.read()

with open(destination_file, "w") as destination:
    destination.write(content.upper())

print("Uppercase content saved in", destination_file)
