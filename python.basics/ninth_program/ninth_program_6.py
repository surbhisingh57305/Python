#inheritance - when one class derives the properties and methods of another class
class Car:
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")

class Toyotacar(Car):  
    def __init__(self,brand):
        self.brand = brand

class Fortuner(Toyotacar):
    def __init__(self,type):
        self.type = type

c1 = Fortuner("diesel")
c1.start()
#multi-level inheritance



        

    