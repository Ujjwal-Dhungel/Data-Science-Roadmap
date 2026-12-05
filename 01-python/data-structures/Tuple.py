#A tuple in python is an ordered collection of elements that cannot be changed after creation(immutable)
#creating a tuple
fruits=("apple","banana","mango")
numbers=(10,20,30,40)
print(fruits)
print(numbers)

#Accessing tuple elements
print(fruits[0])
print(fruits[1])
print(fruits[-1])

#tuple slicing
numbers=(10,20,30,40,50)
print(numbers[1:4])#(20,30,40)
print(numbers[:3])#(10,20,30)
print(numbers[2:])#(30,40,50)

#we cannot directly change,add and remove elements from tuple.
# numbers=(10,20,30)
# numbers[0]=100 # cause error

#tuple method
numbers=(10,20,30,40)
print(numbers.count(20))#2
print(numbers.index(30))#2
print(len(numbers))#4 checking length
#conveting list into tuple
numbers = [10, 20, 30, 40]
result = tuple(numbers)
print(result)

"""1.Important features of tuple
- Ordered collection.
- Allows duplicate values.
- Immutable (cannot be changed).
- Supports indexing and slicing.
- Can store different data types.
- Faster and generally more memory-efficient than lists for fixed collections."""