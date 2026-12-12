# Will create a text file and write content to it
with open("notes.txt", "w") as file:
    file.write("Hello, this text was written to a file.\n")

print("Content written to notes.txt")
