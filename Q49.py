# Q49: Write a program to rename a text file and then display its contents.

import os

old_name = "display_old_sample.txt"
new_name = "display_new_sample.txt"

if not os.path.exists(old_name) and not os.path.exists(new_name):
    with open(old_name, "w") as file:
        file.write("This is the content of the renamed sample file.")

if os.path.exists(old_name):
    if not os.path.exists(new_name):
        os.rename(old_name, new_name)
        print("File renamed successfully.")
    else:
        print("Destination already exists; no file was changed.")

if os.path.isfile(new_name):
    with open(new_name, "r") as file:
        print("File contents:")
        print(file.read())
