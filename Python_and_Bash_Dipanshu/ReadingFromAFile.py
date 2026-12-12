#This code will read the content of the file notes.txt and will print it in the terminal.
with open("notes.txt", "r") as file:
    content = file.read()

print(content)