# Q19: Write a program to store the multiplication table of a given number in a text file.

number = int(input("Enter a number: "))
file_name = "multiplication_table.txt"

with open(file_name, "w") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\n")

print("Multiplication table saved in", file_name)
