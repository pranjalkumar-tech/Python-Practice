# Adding elements
list = [1, 34, 62, 2, 6, 11]

list.append(55)  # 	Adds an element at the end
print(list)

list.extend([10, 20, 30])  #Adds multiple elements
print(list)

list.insert(3, 33)  # Inserts an element at a specified index
print(list)

# Removing Elements
list = [1, 34, 62, 2, 6, 11]

list.remove(62)  # Removes the first matching element
print(list)

list.pop(3)  # 	Removes and returns an element
print(list)

list.pop()  # Removes last elemnt
print(list)

list.clear()  # Removes all elements
print(list)

# Searching and Counting Elements
list = [1, 34, 62, 2, 6, 11, 6]

print(list.index(62))  # Returns the index of the first matching element

print(list.count(6))  # Counts occurrences of an element

# Sorting and Reversing
list = [1, 34, 62, 2, 6, 11, 6]

list.sort()  # 	Sorts the list
print(list)

list.reverse()  # Reverses the list
print(list)