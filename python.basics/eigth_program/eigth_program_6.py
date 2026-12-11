class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks


    def get_average(self):#def ke just neeche def rkho tab run hoga
        sum = 0
        for val in self.marks:
         sum+=val
        print("average is", sum/len(self.marks))
s1 = Student("karan",[95,97,98])
s1.get_average()