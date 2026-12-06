with open("Identical1.txt", "r") as file:
    content1 = file.read()

with open("Identical2.txt", "r") as file:
    content2 = file.read()

if content1 == content2:
    print("Yes, they have same content.")
else:
    print("No, they dont have same content,")