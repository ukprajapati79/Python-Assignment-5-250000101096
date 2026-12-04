# Q48: Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os

file_name = "size_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Checking the size of this sample file.")
except FileExistsError:
    pass

if os.path.exists(file_name):
    print("File exists.")
    print("File size:", os.path.getsize(file_name), "bytes")
else:
    print("File does not exist.")
