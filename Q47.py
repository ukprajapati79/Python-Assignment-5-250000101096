# Q47: Write a program to check whether a specified path represents a file or directory.

import os

path = input("Enter a file or directory path: ")

if os.path.isfile(path):
    print("The given path is a file.")
elif os.path.isdir(path):
    print("The given path is a directory.")
else:
    print("The path does not exist.")
