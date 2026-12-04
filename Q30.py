# Q30: Write a program to demonstrate the use of close() and check whether a file is closed.

file_name = "close_demo.txt"

file = open(file_name, "w")
file.write("Demonstrating close method.")
print("Is file closed?", file.closed)

file.close()
print("Is file closed after close()?", file.closed)
