#adding new content
# Read function
def read_file():
    with open("data.txt", "r") as f:
        print(f.read())

# Write function
def write_file():
    with open("data.txt", "w") as f:
        content = input("Enter content: ")
        f.write(content)
    print("File written successfully")

# Append function
def append_file():
    with open("data.txt", "a") as f:
        content = input("Enter new content: ")
        f.write("\n" + content)
    print("Content added successfully")

write_file()
append_file()
read_file()