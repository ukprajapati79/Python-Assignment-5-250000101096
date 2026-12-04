# Q40: Write a program to merge the contents of two text files into a third file.
first_file = "first_part.txt"
second_file = "second_part.txt"
merged_file = "merged_output.txt"

for file_name, sample_text in (
    (first_file, "This is the first file.\n"),
    (second_file, "This is the second file.\n"),
):
    try:
        with open(file_name, "x") as sample_file:
            sample_file.write(sample_text)
    except FileExistsError:
        pass

with open(merged_file, "w") as output_file:
    for file_name in (first_file, second_file):
        with open(file_name, "r") as source_file:
            output_file.write(source_file.read())

print(f"Files merged into {merged_file}")
