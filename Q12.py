# Q12: Write a program to write five student names into a text file.

file_name = "students.txt"
names = []

for i in range(5):
    name = input(f"Enter student name {i + 1}: ")
    names.append(name)

with open(file_name, "w") as file:
    for name in names:
        file.write(name + "\n")

print("Student names saved in", file_name)
