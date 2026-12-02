comment = input("Enter your comment: ")

p1 = "make a lot of money"
p2 = "buy now"
p3 = "subscribe this"
p4 = "click this"

comments = comment.lower()

if p1 in comments or p2 in comments or p3 in comments or p4 in comments:
    print("This is a spam comment.")

else:
    print("This is not a spam comment.")