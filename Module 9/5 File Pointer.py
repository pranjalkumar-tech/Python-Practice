# tell()
with open("pointer.txt", "r") as file:
    print(file.tell())  # at 0

    file.read(5)
    print(file.tell())  # at 5 

# seek()
with open("pointer.txt", "r") as file:

    file.seek(6)
    print(file.read())