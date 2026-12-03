n = int(input("enter a number: "))

m = 1
for i in range(1, n+1):
    m *= i
print("The factorial:", m)