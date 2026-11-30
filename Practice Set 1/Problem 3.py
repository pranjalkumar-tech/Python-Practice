import os

path = r"C:\Users\kumar\Desktop\Python Practice\Python ChapterWise Notes"

contents = os.listdir(path)

for item in contents:
    print(item)