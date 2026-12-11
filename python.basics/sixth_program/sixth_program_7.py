#function

def print_fact(n):
 i = 1
 fact = 1 
 while i<=n:
   fact *= i
   i+=1
 print(fact)

print_fact(5)
