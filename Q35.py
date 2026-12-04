# Q35: Write a program to search for a specific word in a file and display whether it exists.

file_name = "search_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python is a popular programming language.")
except FileExistsError:
    pass

word = input("Enter word to search: ")

with open(file_name, "r") as file:
    content = file.read()

if word.lower() in content.lower():
    print("Word found in the file.")
else:
    print("Word not found in the file.")
