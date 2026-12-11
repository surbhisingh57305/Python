#recursion
#sum of n natural number by recursion

def calc_sum(n):
    if(n==0):
        return 0
    return calc_sum(n-1)+n
    
#call stack ke concept se smjho last wali value hi final value ke tarah return hogi beech wali nhi
print(calc_sum(10))

