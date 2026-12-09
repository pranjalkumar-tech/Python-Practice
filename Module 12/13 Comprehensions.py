# List Comprehension
list1 = [1, 2, 3, 4]

# Creating second list for square of 1st list
list2 = [i**2 for i in list1]
print(list2)

# Using conditions, creating 3rd list of even numbers of list 1 
list3 = [i for i in list1 if i  % 2 == 0]
print(list3)
#__________________________________________________________________________________________________________________________________________________


# Set Comprehension
set1 = {1, 2, 2, 3, 4, 4, 5}

# Creating a set of uniques elements from set1
set2 = {i for i in set1}
print(set2)
#__________________________________________________________________________________________________________________________________________________


# Dictionary Comprehension
list = ["Rahul", "Harry", "Pranjal"]

# Creating a dict using list
dict = {i: i for i in list}
print(dict)