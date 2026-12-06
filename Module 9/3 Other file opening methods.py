# Appending to a File
file = open("read.txt", "a")  # Adds new data to the end of a file
file.write("\nNew Content")  
file.close()

# Closing a File
file = open("read.txt", "r")  # Closes an opened file
file.close()