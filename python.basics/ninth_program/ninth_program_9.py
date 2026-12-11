class Person:
    name = "anonymous"
    
    def changename(self,name):
        self.name = name

p1 = Person()
p1.changename("rahul")
print(p1.name)
print(Person.name)