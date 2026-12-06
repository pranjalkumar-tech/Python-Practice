word = "Donkey"

with open("P4.txt", "r") as file:
    content = file.read()

newcontent = content.replace(word, ("#") * len(word))

with open("P4.txt", "w") as file:
    file.write(newcontent)