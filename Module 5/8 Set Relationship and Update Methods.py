# Set Relationship Methods
a = {1, 2}
b = {1, 2, 3, 4}
c = {5, 6}

print(a.issubset(b))  # Checks whether all elements exist in another set

print(b.issuperset(a))  # Checks whether it contains all elements of another set

print(c.isdisjoint(a))  # Checks whether two sets have no common elements


# Set Update Methods
a = {1, 2, 3}
b = {2, 3, 4}
a.intersection_update(b)
print(a)  # {2, 3}

a = {1, 2, 3}
b = {2, 3, 4}
a.difference_update(b)
print(a)  # {1}

a = {1, 2, 3}
b = {2, 3, 4}
a.symmetric_difference_update(b)
print(a)  # {1, 4}