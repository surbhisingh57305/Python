class Car:
    def __init__(self):
        self.acc = False #abhi press nhi kiya acelerator
        self.brake = False
        self.clutch = False
    def start(self):
        self.clutch = True
        self.acc = True
        print("car started")

car1 = Car()
car1.start()
#this is abstraction unnnecesaary chizein htadi only showing important