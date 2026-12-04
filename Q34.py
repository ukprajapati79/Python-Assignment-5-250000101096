# Q34: Write a program to count the occurrences of a particular word in a text file.

file_name = "word_count_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python is easy. Python is powerful. I like Python.")
except FileExistsError:
    pass

word = input("Enter word to count: ")

with open(file_name, "r") as file:
    words = file.read().lower().split()

print("Occurrences:", words.count(word.lower()))
