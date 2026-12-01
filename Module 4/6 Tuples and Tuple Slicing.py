t1 = (10, "Python", True, "Java", 345.6, 20, "C++")
print(t1)

t2 = (10,)  # Must contains a comma
print(t2)


# Tuple Slicing
t3 = (10, 20, 30, 40, 50)

print(t3[1:3])   # (20, 30)
print(t3[1:])    # (20, 30, 40, 50)
print(t3[:4])    # (10, 20, 30, 40)
print(t3[-4:-1]) # (20, 30, 40)
print(t3[::2])   # (10, 30, 50)
print(t3[::-1])  # (50, 40, 30, 20, 10)