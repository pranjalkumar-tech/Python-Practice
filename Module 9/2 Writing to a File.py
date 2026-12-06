# write()
file = open("write.txt", "w")
file.write("Hello Python")
file.close()

# writelines()
file = open("demo.txt", "w")
file.writelines(["Hello\n", "Python\n", "World\n"])
file.close()