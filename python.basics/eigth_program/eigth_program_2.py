class Student:
    #parameterized constructor
    def __init__(self,fullname, marks):
        self.name = fullname
        self.marks = marks
        print("adding new student in database..")
s1 = Student("karan", 87)
print(s1.name,s1.marks)
s2 = Student("arjun",97)
print(s2.name, s2.marks)