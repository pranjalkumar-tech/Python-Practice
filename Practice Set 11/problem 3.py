class employee:
    salary = 50000
    increment = 0

    @property
    def main(self):
        return self.salary + self.increment

    @main.setter
    def main(self, increment):
        self.increment = increment

i = employee()
i.main = 20000
print(i.main)