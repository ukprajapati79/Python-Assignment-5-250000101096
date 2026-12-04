# Q45: Write a program to create a new directory using the os module.

import os

directory_name = "sample_directory"

if not os.path.exists(directory_name):
    os.mkdir(directory_name)
    print("Directory created successfully.")
else:
    print("Directory already exists.")
