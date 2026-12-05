#copying file content
#Copying file content is the process of reading data from one file and writing the same data into another file.
# Opening source file in read mode
f1 = open("source.txt", "r")

# Reading content
content = f1.read()

# Opening destination file in write mode
f2 = open("destination.txt", "w")

# Writing content
f2.write(content)

# Closing files
f1.close()
f2.close()

print("File copied successfully")
"""File opening modes
Mode	Description
r	Read mode
w	Write mode (overwrites existing content)
a	Append mode
x	Creates a new file
r+	Read and write mode"""

#Exception handling
try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))

    print("Result =", a / b)

except ValueError:
    print("Please enter numbers only")

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Thank you")
# comman exception types
"""Exception	    Meaning
ZeroDivisionError	Division by zero
ValueError	        Invalid value
TypeError	        Incorrect data type
NameError	        Variable not defined
IndexError	        Invalid list index
KeyError	        Dictionary key not found
FileNotFoundError	File does not exist"""