class Student:
    college_name = "IIT Guwahati" 
    name = "anonymous"
    def __init__(self,fullname, marks):
        self.name = fullname  
        self.marks = marks 
    def welcome(self): #method
        print("welcome student", self.name)
    def get_marks(self):
        print(s1.marks)


        
s1 = Student("karan", 87)
print(s1.name,s1.marks,s1.college_name)
s1.welcome()
s1.get_marks()
s2 = Student("arjun",97)
print(s2.name, s2.marks,s2.college_name)
s2.welcome()
s2.get_marks()
