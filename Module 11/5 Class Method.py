class employee:
    a = 1       # Class Att

    @classmethod    
    def show(cls):
        print(cls.a)

b = employee()

b.a = 2  # Instance Att

b.show()  # Still show's class att 