s = "hello python"
print(s.upper())                    # HELLO PYTHON
print(s.lower())                    # hello python
print(s.capitalize())               # Hello python
print(s.title())                    # Hello Python


s = "hello python"
print(len(s))                       # 12
print(s.replace("python", "world")) # hello world
print(s.find("python"))             # 6
print(s.count("o"))                 # 2
print(s.startswith("hello"))        # True
print(s.endswith("python"))         # True


s = "  hello python  "
print(s.strip())   # Removes both sides
print(s.lstrip())  # Removes left side
print(s.rstrip())  # Removes right side


s = "Hello Python World"
print(s.split())  # ['Hello', 'Python', 'World']
s = ["Hello", "Python", "World"]
print(" ".join(s))  # Hello Python World
print("-".join(s))  # Hello-Python-World
print(",".join(s))  # Hello,Python,World
print("".join(s))   # HelloPythonWorld


s = "Python"
print(s.isalpha())  # True
s = "123"
print(s.isdigit())  # True
s = "Python123"
print(s.isalnum())  # True