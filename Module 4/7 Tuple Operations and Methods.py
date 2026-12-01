# Tuple Operations
# Concatenation
t1 = (1, 2)
t2 = (3, 4)
t3 = t1 + t2
print(t3)  # (1, 2, 3, 4)

# Repetition
t1 = (1, 2)
t2 = t1 * 2
print(t2)  # (1, 2, 1, 2)

# Membership
t1 = (1, 2, 3, 4)
print(2 in t1)  # True

# Comparison
t1 = (1, 2, 3)
t2 = (1, 2, 4)
print(t1 == t2)  # False


# Tuple Methods
a = (10, 20, 30, 20, 40)

print(a.count(20))  # 2
print(a.index(30))  # 2