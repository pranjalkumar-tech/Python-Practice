list = ["Apple", "Orange", 5, 345.6, False, "Akash", "Rohan"]
print(list)

list[0] = "Mango"  # List is mutable
print(list)

# List Slicing
print(list[0])  # returns the value at index 0
print(list[0:4])  # returns value from 0 to 3 index
print(list[0:4:2])  # returns value from 0 to 4 at interval of 2
print(list[-3:-1])  # returns value from -3 to -2 index