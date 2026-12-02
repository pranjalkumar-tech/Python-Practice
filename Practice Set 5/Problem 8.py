d = {}

n1 = input("Enter your friend 1 name: ")
l1 = input("Enter your language: ")
d.update({n1: l1})

n2 = input("Enter your friend 2 name: ")
l2 = input("Enter your language: ")
d.update({n2: l2})

n3 = input("Enter your friend 3 name: ")
l3 = input("Enter your language: ")
d.update({n3: l3})

n4 = input("Enter your friend 4 name: ")
l4 = input("Enter your language: ")
d.update({n4: l4})

print(d)

# as duplicate values are allowed in dict, we can enter the same language for different friends.