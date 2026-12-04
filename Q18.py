# Q18: Write a program to write student details such as name, roll number and marks into a file.

file_name = "student_details.txt"

name = input("Enter student name: ")
roll_number = input("Enter roll number: ")
course = input("Enter course: ")

with open(file_name, "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Roll Number: " + roll_number + "\n")
    file.write("Course: " + course + "\n")

print("Student details saved.")
