#making strings mutable

def mutate_strings(string,position,character):
    l = list(string) #convert it in list as they are mutable
    l[position] = character
    string ="".join(l)
    return string

string = input()
i,c = input().split()
result =mutate_strings(string,int(i),c)
print(result)