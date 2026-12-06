class employee:          # class
    language = "Python"  # Attitbutes
    salary = 120000      # Attitbutes

# Employee 1
harry = employee()
harry.name = "Harry"     # instance Attributes
harry.language = "Java"  # instance Attributes

print(harry.name, harry.language, harry.salary)

# Prefer instance Attributes(harry.language = "Java") over class attributes(language = "Python")