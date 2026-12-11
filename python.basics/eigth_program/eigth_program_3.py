class Student:
    college_name = "IIT Guwahati" #class attribute . not in constructor
    def __init__(self,fullname, marks):
        self.name = fullname #instance attribute denoted by self.variable
        self.marks = marks #instance attribute

        print("adding new student in database..")
s1 = Student("karan", 87)
print(s1.name,s1.marks,s1.college_name)