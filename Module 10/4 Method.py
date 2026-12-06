class employee:         
    language = "Python" 
    salary = 120000     

    def getinfo(self):  # Instance Method
        print("The language is", self.language, "and the salary is", self.salary)

    @staticmethod       # Static method
    def greet():
        print("Good Morning")
            
harry = employee()
harry.getinfo()
harry.greet()