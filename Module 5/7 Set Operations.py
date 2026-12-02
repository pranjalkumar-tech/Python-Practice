a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.union(b))  # Combines all unique elements
print(a | b)

print(a.intersection(b))  # Returns common elements
print(a & b)

print(a.difference(b))  # Returns elements present only in the first set
print(a - b)

print(a.symmetric_difference((b)))  # Returns elements not common to both sets
print(a ^ b)