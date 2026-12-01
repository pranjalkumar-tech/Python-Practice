# Nested Tuples
a = ((10, 20), (30, 40))

print(a[0])     # (10, 20)
print(a[0][0])  # 10
print(a[0][1])  # 20
print(a[1][0])  # 30
print(a[1][1])  # 40


# Tuple and List Conversion
a = (10, 20, 30)

b = list(a)  # Convert tuple to list
print(b)  # [10, 20, 30]

c = tuple(b)  # Convert list to tuple
print(c)  # (10, 20, 30)