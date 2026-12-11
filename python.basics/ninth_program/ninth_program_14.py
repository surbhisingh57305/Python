# polymorphism - same operator is allowed to have different meanings
#we will define a function to add them
class Complex:
    def __init__(self,real,imaginary):
        self.real = real
        self.imaginary = imaginary

    def show(self):
        print(self.real,"i +",self.imaginary,"j")
    def add(self,num2):
        newReal = self.real+num2.real
        newImag = self.imaginary +num2.imaginary
        return Complex(newReal,newImag)

num1 = Complex(3,5)
num1.show()
num2 = Complex(9,8)
num2.show()
num3 = num1.add(num2)
num3.show()