# Q25: Write a program to demonstrate opening a file in write and read mode (w+).

file_name = "wplus_mode.txt"

with open(file_name, "w+") as file:
    file.write("This file is opened in w+ mode.")
    file.seek(0)
    print(file.read())

print("File closed after the with block.")
