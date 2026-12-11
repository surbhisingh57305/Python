#recursion
#printing each element of a list
names = ["surbhi", "madhavi","anurag","papa","mummy","laddu"]
def ele(list,idx):
    if(idx==len(list)):
        return
    print(list[idx])
    ele(list,idx+1)
print(ele(names,0))
