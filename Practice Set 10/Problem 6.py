from random import randint  # help to directly write randint instead of random.randit

trainno = int(input("Enter your train number: "))

class train:

    def __init__(harry, trainno):
        harry.trainno = trainno

    def book(self, fro, to):
        print(f"Ticket is booked in train no: {self.trainno} from {fro} to {to}")

    def trainstatus(self):
        print(f"Train no: {self.trainno} is running on time") 

    def trainfare(self, fro, to):
        print(f"Ticket fare in train no: {self.trainno} from {fro} to {to} is {randint(1, 5000)}")

t = train(trainno)
t.book("Delhi", "Raipur")
t.trainstatus()
t.trainfare("Delhi", "Raipur")