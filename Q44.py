# Q44: Write a program to delete an existing file using the os module.
import os

file_name = "delete_sample_created_by_program.txt"

try:
    with open(file_name, "x") as sample_file:
        sample_file.write("This sample file will be deleted by this program.")
except FileExistsError:
    print("The sample file already exists. It was left untouched.")
else:
    if os.path.isfile(file_name):
        os.remove(file_name)
        print("The sample file created by this run was deleted.")
