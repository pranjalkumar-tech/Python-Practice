class programmer:
    company = "Microsoft"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

p = programmer("Harry", "1200000")  # Harry
print(p.name, p.salary, p.company)

r = programmer("Rohan", "1300000")  # Rohan
print(r.name, r.salary, r.company)