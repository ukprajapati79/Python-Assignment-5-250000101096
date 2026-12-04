# Q15: Write a program to append additional text to an existing file.

file_name = "append_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("This is the original content.\n")
except FileExistsError:
    pass

new_text = input("Enter text to append: ")

with open(file_name, "a") as file:
    file.write(new_text + "\n")

print("Text appended successfully.")
