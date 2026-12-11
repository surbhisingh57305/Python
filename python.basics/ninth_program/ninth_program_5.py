#inheritance - when one class derives the properties and methods of another class
class Car:
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")
class Toyotacar(Car):  #inheritance
    def __init__(self,name):
        self.name = name
c1 = Toyotacar("fortuner")
c2 = Toyotacar("prius")

c1.start()
print(c1.name)
#this is called single inheritance

        

    