with open("poem.txt", "r") as file:
    content = file.read()

with open("poem2.txt", "w") as file:
    file.write(content)