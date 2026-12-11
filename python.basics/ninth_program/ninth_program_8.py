class Car:
    def __init__(self,type):
        self.type = type   #hmne main class ke andar bhi ek constructor add krdiya
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")

class Toyotacar(Car):
    def __init__(self,name,type):
        self.name = name
        super().__init__(type)  #calling the variable of parent class


c1 = Toyotacar("fortuner", "electric")  #name and type
print(c1.name,c1.type)
c1.start()



        

    