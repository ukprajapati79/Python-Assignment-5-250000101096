# Q39: Write a program to read a file and write its contents into another file in reverse character order.

source_file = "reverse_source.txt"
destination_file = "reverse_copy.txt"

try:
    with open(source_file, "x") as file:
        file.write("Python file handling")
except FileExistsError:
    pass

with open(source_file, "r") as source:
    content = source.read()

with open(destination_file, "w") as destination:
    destination.write(content[::-1])

print("Reversed content saved in", destination_file)
