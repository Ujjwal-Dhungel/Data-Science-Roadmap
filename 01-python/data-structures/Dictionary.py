#lets see how dictionary works on py
student={
    "Name":"Ujjwal",
    "Age":21,
    "Grade":"A"
}
for key,value in student.items():
    print(key,value)

#Accessing values
print(student["Name"])
print(student["Age"])

#Adding new item
student["city"]="Jhapali"
print(student)

#Removing value
student.pop("Grade")
print(student)

#1. Useful dictionary methods
# Method	Description
# keys()	Returns all keys
# values()	Returns all values
# items()	Returns key-value pairs
# get()	Gets a value safely
# pop()	Removes an item
# clear()	Removes all items
# update()	Updates dictionary

#2. Important characteristics
# - Stores data in key-value pairs.
# - Keys must be unique.
# - Keys must be immutable (e.g. strings, numbers, tuples).
# - Values can be of any data type.
# - Dictionaries are mutable (can be changed).
# - Dictionaries preserve insertion order.