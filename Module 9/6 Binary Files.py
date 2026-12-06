with open("demo.bin", "wb") as file:  # writing in binary
    file.write(b"Hello Python")


with open("demo.bin", "rb") as file:  # reading in binary
    print(file.read())