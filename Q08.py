# Q8: Write a program to count the total number of words in a text file.

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python is easy to learn")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    words = file.read().split()

print("Number of words:", len(words))
