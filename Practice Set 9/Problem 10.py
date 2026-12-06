with open("Wipe.txt", "r") as file:
    content = file.read()

with open("Wipe.txt", "w") as file:
    file.write("")