class Person:
    name = "anonymous"
    
    def changename(self,name):
        Person.name = name  #if we want to make change in class attribute

p1 = Person()
p1.changename("rahul")
print(p1.name)
print(Person.name)