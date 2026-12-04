# Q20: Write a program to store the first 100 natural numbers in a text file.

file_name = "natural_numbers.txt"

with open(file_name, "w") as file:
    for number in range(1, 101):
        file.write(str(number) + "\n")

print("First 100 natural numbers saved.")
