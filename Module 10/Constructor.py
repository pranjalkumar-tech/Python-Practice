class employee:         
    language = "Python" 
    salary = 1200000

    def __init__(self, name, language, salary):  # Dunder method is automatically called
        self.name = name
        self.language = language
        self.salary = salary
        print(("I am calling an object"))     

    def getinfo(self):
        print("The language is", self.language, "and the salary is", self.salary)

    @staticmethod
    def greet():
        print("Good Morning")
            
harry = employee("Harry", "JavaScript", 1300000)
print(harry.name, harry.language, harry.salary)

rohan = employee("Rohan", "C++", 1400000)
print(rohan.name, rohan.language, rohan.salary)