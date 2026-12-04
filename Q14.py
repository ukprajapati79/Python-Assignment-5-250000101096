# Q14: Write a program to accept text from the user and store it in a file.

file_name = "user_text.txt"
text = input("Enter text to save: ")

with open(file_name, "w") as file:
    file.write(text)

print("Text saved in", file_name)
