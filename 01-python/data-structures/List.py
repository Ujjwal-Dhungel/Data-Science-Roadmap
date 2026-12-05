# Python List Program
numbers = [10, 20, 30, 40, 50]

# Print the list
print("List:", numbers)

# Add an element
numbers.append(60)
print("After adding:", numbers)

# Remove an element
numbers.remove(20)
print("After removing:", numbers)

# Access an element
print("First element:", numbers[0])

# Find largest and smallest
print("Largest number:", max(numbers))
print("Smallest number:", min(numbers))

# Find sum and length
print("Sum:", sum(numbers))
print("Length:", len(numbers))

# Sort the list
numbers.sort()
print("Sorted list:", numbers)

# Reverse the list
numbers.reverse()
print("Reversed list:", numbers)