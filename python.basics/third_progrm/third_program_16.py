list = [1,2,3,2,1]
copy1 = list.copy()
list.reverse()
print(list)
if(copy1==list):
    print("palindrome")
else:
    print("not a palindrome")

