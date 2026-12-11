# property method
class Student:
    def __init__(self,phy,chem,math):
        self.phy = phy
        self.chem = chem
        self.math = math
        


# here percentage value should change acc to calculation so we should make it as a property
    @property
    def percentage(self):
     return str((self.phy+self.chem+self.math)/3) + "%"
s1 = Student(99,88,87)
print(s1.percentage)
s1.phy = 87