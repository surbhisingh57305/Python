#conditional
a = int(input("enter 1st number:"))
b = int(input("enter 2nd number:"))
c = int(input("enter 3rd number:"))
if(a>b and a>c):
    print("greatest number is a")
elif(b>a and b>c):
    print("greatest number is b")
elif(c>a and c>b):
    print("greatest number is c")
