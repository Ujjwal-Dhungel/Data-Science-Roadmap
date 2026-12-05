#A set is an unordered collection of unique elements.
#It doesnot allow duplicate values.

#1.Creating a set
numbers={10,20,30,40}
fruits={"apple","banana","mango"}
print(numbers)
print(fruits)

#duplicate values are not allowed
numbers={10,10,20,20,30}
print(numbers)

#adding elements
numbers={10,20,30}
numbers.add(40)
print(numbers)

# Adding multiple element
numbers={10,20,30}
numbers.update([40,50,60])
print(numbers)

#Removing elements
numbers={10,20,30,40}
numbers.remove(20)#shows error if value not exist
numbers.discard(30)#without error if value not exist
print(numbers)

#set operation
#Union(|)
a={1,2,3}
b={3,4,5}
print(a|b)#{1,2,3,4,5}

#Intersection
print(a&b)

# Difference
print(a-b)

#symmetric difference(^)
print(a^b)#find element which are not comman

"""1. Other useful set methods
Method	Description
add()	    Adds one element
update()	Adds multiple elements
remove()	Removes an element
discard()	Removes without an error
pop()	    Removes an arbitrary element
clear()	    Removes all elements
copy()	    Copies a set
union()	    Combines sets
intersection()	Finds common elements
difference()	Finds different elements
issubset()	    Checks subset
issuperset()	Checks superset"""