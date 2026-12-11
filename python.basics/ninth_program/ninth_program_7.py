class A:
    varA = "welcome to class A"
class B:
    varB = "welcome to class B"

class C(A,B):
    varC = "welcome to class C"

c1 = C()
print(c1.varA)
print(c1.varB)
print(c1.varC)
# this is multiple inheritance where one class inherits properties from 2 or more classes
