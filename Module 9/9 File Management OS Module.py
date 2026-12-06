import os

# Checking File Existence
print(os.path.exists("OS.txt"))

# Renaming a file
os.rename("OS.txt", "OS2.txt")

# Deleting a file
os.remove("OS3.txt")