class employee:         
    language = "Python" 
    salary = 1200000

    def __init__(self, name="Unknown", language="Any", salary="Average"):  # Dunder method is automatically called
        self.name = name
        self.language = language
        self.salary = salary
        print(("I am calling an object"))     

    def getinfo(self):
        print("The language is", self.language, "and the salary is", self.salary)

unknown = employee()  # Constructor with Default Arguments
print(unknown.name, unknown.language, unknown.salary)
unknown.getinfo()

harry = employee("Harry", "JavaScript", 1300000)  # Parameterized Constructor
print(harry.name, harry.language, harry.salary)
harry.getinfo()

rohan = employee("Rohan", "C++", 1400000)         # Parameterized Constructor
print(rohan.name, rohan.language, rohan.salary)
rohan.getinfo()