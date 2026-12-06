# readable()
with open("size.txt", "r") as file:
    print(file.readable())

# writable()
with open("size.txt", "a") as file:
    print(file.writable())

# seekable()
with open("size.txt", "r") as file:  # Checks whether the file pointer supports
    print(file.seekable())

# truncate()
with open("size.txt", "r+") as file:
    file.truncate(5)
    print(file.read())