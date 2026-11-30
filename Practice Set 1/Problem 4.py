import os

path = "C:/"  # Specify the directory path

contents = os.listdir(path)  # Get the contents of the directory

for item in contents:  # Print each file and folder
    print(item)