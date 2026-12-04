# Q43: Write a program to rename an existing file using the os module.

import os

old_name = "rename_source_sample.txt"
new_name = "rename_result_sample.txt"

# Create a file owned by this program if it is not already present.
if not os.path.exists(old_name) and not os.path.exists(new_name):
    with open(old_name, "w") as file:
        file.write("This file will be renamed.")

if os.path.exists(old_name):
    if not os.path.exists(new_name):
        os.rename(old_name, new_name)
        print("File renamed successfully.")
    else:
        print("Destination already exists; no file was changed.")
elif os.path.exists(new_name):
    print("The sample file has already been renamed.")
else:
    print("Source file not found.")
