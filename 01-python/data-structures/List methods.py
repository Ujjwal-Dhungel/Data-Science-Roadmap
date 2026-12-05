# A list in Python is a built-in data type used to store multiple items in a single variable.
# Lists are:
# - Ordered
# - Mutable (can be changed)
# - Allow duplicate values
# - Able to store different data types

#creating a list
fruits=["apple","banana","mango"]
print(fruits)


#Accessing
print(fruits[0])
print(fruits[1])
print(fruits[-1])


#Adding elements
fruits.append("orange")
fruits.insert(1,"grapes")


#Removing elements
fruits.remove("banana")
fruits.pop()
del fruits[0]


#updating elements
fruits=["apple","banana","mango"]
fruits[1]="orange"
print(fruits)

#list slicing
numbers=[10,20,30,40,50]
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])

#looping through a list
numbers=[10,20,30,40,50]
for num in numbers:
    print(num)

"""1. Important list methods
Method	    Description
append()	Adds an element
insert()	Inserts an element
remove()	Removes a specific element
pop()	    Removes an element by index (last by default)
sort()	    Sorts the list
reverse()	Reverses the list
count()	    Counts occurrences
index()	    Returns the index
clear()	    Removes all elements
copy()	    Copies the list"""
