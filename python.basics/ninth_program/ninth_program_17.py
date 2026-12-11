class Employee:
    def __init__(self,role,department,salary):
        self.role = role
        self.department = department
        self.salary = salary
    def showDetails(self):
        print("role-",self.role,"department-",self.department,"salary-",self.salary)


class Engineer(Employee):
    def __init__(self,name,age):
        self.name = name
        self.age = age
        super().__init__("software developer","civil","75000")


e1 = Engineer("surbhi","18")
print("name-",e1.name,"age-",e1.age)
e1.showDetails()
    