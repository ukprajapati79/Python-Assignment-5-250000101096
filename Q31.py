# Q31: Write a program to count the number of vowels in a text file.
file_name = "vowels_sample.txt"

try:
    with open(file_name, "x") as sample_file:
        sample_file.write("Python programming is interesting.")
except FileExistsError:
    pass

with open(file_name, "r") as sample_file:
    content = sample_file.read().lower()

vowel_count = sum(character in "aeiou" for character in content)
print("Number of vowels:", vowel_count)
