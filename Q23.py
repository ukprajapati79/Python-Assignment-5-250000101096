# Q23: Write a program to demonstrate opening a file in append mode (a).

file_name = "append_mode.txt"

file = open(file_name, "a")
file.write("A new line is appended to the file.\n")
file.close()

print("Text appended and file closed.")
