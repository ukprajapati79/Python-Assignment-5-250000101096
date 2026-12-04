# Q27: Write a program to display the current file pointer position using tell().

file_name = "tell_demo.txt"

with open(file_name, "w") as file:
    file.write("Python programming")

with open(file_name, "r") as file:
    print("Initial position:", file.tell())
    file.read(6)
    print("Position after reading 6 characters:", file.tell())
