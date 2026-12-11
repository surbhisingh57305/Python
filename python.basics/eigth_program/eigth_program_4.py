class Student:
    college_name = "IIT Guwahati" 
    name = "anonymous"
    def __init__(self,fullname, marks):
        self.name = fullname #object attribute has more priority if same variable is object as well as class attribute
        self.marks = marks 

        print("adding new student in database..")
s1 = Student("karan", 87)
print(s1.name,s1.marks,s1.college_name)