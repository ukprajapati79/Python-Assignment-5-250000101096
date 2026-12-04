# Q36: Write a program to find the longest word in a text file.

file_name = "longest_word_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python programming is interesting and useful.")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    words = file.read().split()

if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
    print("Length:", len(longest))
else:
    print("The file is empty.")
