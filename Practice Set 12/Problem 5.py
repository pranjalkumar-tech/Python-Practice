n = int(input("Enter a number: "))

table = [i*n for i in range(1, 11)]

with open("Table.txt", "a") as f:
    f.write(f"The table of {n} is: {str(table)} \n")