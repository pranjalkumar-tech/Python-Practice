a  = [1,2,34234,53,6234235,64343, 65,754,45,55]

def show(n):
    return (n % 5 ==0)

b = filter(show, a)
print(list(b))