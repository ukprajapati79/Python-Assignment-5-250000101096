# Q50: Write a program to create a text file, write data into it, read its contents, close it and finally delete it.
import os

file_name = "complete_file_handling_sample.txt"

try:
    file = open(file_name, "x")
except FileExistsError:
    print("A sample file with this name already exists. It was not changed.")
else:
    file.write("Demonstration of file handling operations.")
    file.close()
    print("File closed:", file.closed)

    file = open(file_name, "r")
    print("File content:", file.read())
    file.close()

    if os.path.isfile(file_name):
        os.remove(file_name)
        print("Sample file created by this run was deleted.")
