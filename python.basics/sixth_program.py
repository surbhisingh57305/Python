#function
#now we want error should not come then we will give default values
def calc_prod(a,b=4):
    prod = a*b
    print(prod)
    return prod

calc_prod(3)

#default argument should not follow non default