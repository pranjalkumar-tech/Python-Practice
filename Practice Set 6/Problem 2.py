s1 = int(input("Enter marks of subject 1: "))
s2 = int(input("Enter marks of subject 2: "))
s3 = int(input("Enter marks of subject 3: "))

percentage = (s1 + s2 + s3) / 3

if percentage >= 40 and s1 >= 33 and s2 >= 33 and s3 >= 33:
    print("You are passed")
else:
    ("You are failed")

print("Your percentage is:", percentage)