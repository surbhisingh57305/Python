class Student():
    def __init__(self,name):
        self.name = name
s1 = Student("surbhi")
del s1.name #particular variable can also be deleted
print(s1)#delete hogaya to error dikhaega