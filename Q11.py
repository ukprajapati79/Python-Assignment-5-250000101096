# Q11: Write a program to create a new text file and write a welcome message into it.

file_name = "welcome.txt"

with open(file_name, "w") as file:
    file.write("Welcome to Python file handling!")

print("Message written to", file_name)
