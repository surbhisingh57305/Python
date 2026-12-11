class Person:
    name = "anonymous"
    
    def changename(self,name):
        self.__class__.name = "rahul" #if we want to make change in class attribute  2nd method

p1 = Person()
p1.changename("rahul")
print(p1.name)
print(Person.name)