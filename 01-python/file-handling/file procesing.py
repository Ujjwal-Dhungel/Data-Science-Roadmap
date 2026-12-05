#counting words in file
f = open("student.txt", "r")
content = f.read()
words = content.split()
count = len(words)
print("Total words:", count)
f.close()