#recursion
def show(n):
    if(n==0):
        return #jab 0 hojaye to return hojana ise dena jruri h ise base case kehte h
    print(n)
    show(n-1)

show(5)#loop wala kaam recursion kr rha h

