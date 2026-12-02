# Adding Elements
a = {10, 20, 30}

a.add(40)  # Adds a single element
print(a)

a.update([50,60,70])  # 	Adds multiple elements
print(a)


# Removing elemnts
a = {10, 20, 30, 40, 50}

a.remove(20)  # Removes a specified element
print(a)

a.discard(60)  # Removes an element without raising an error if absent
print(a)

a.pop()  # Removes and returns an arbitrary element
print(a)

a.clear()  # Removes all elements
print(a)