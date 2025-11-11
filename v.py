# Creating a list
fruits = ["mango", "papaya", "pineapple", "strawberry", "guava"]

# Accessing elements
print("First fruit:", fruits[0])

# Slicing list
print("First three fruits:", fruits[0:3])

# Modifying list
fruits[1] = "dragonfruit"
print("After modifying second fruit:", fruits)

# Adding elements
fruits.append("lychee")         # Add to end
fruits.insert(2, "kiwi")        # Insert at index 2
print("After adding elements:", fruits)

# Removing elements
fruits.remove("mango")          # Remove by value
del fruits[3]                   # Delete by index
print("After removing elements:", fruits)

# Sorting list
fruits.sort()
print("Sorted list:", fruits)

# Reversing list
fruits.reverse()
print("Reversed list:", fruits)

# Finding length
print("Length of list:", len(fruits))

# Looping through list
print("Looping through list:")
for fruit in fruits:
    print(fruit)
