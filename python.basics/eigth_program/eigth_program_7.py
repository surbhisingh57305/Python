class Student:
    def __init__(self,name):
        self.name = name
        


    @staticmethod #ye class level par h isliye sbke lie same 
    def hello():
        print("hello")

s1 = Student("karan")
print(s1.name)