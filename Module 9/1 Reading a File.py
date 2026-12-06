# read()
file = open("read.txt", "r")
print(file.read())
file.close()

# readline()
file = open("read.txt", "r")
print(file.readline())
file.close()

# readlines()
file = open("read.txt", "r")
print(file.readlines())
file.close()

# Reading Using a Loop
file = open("read.txt", "r")

for line in file:
    print(line)
file.close()