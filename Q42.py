# Q42: Write a program to display the name and other available information of a file using appropriate file-related functions.

import os

file_name = "file_info_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Sample content.")
except FileExistsError:
    pass

if os.path.isfile(file_name):
    print("File name:", os.path.basename(file_name))
    print("File size:", os.path.getsize(file_name), "bytes")
    print("Absolute path:", os.path.abspath(file_name))
else:
    print("File does not exist.")
