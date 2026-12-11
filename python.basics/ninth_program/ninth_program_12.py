class Person:
    name = "anonymous"
    
    # 3rd method which is called class method
    @classmethod
    def changename(cls,name):
        cls.name = name

p1 = Person()
p1.changename("rahul")
print(p1.name)
print(Person.name)