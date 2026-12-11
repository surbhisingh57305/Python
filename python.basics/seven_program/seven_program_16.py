f = open("practice.txt", "r")
data = f.read()
if(data.find("learning")!=-1):#hme exact index nhi pta to hum -1 likhenge kyunki agar learning hua bhi to -1 par nhi hoga
    print("found learning")
else:
    print("not found")


#checking for line in which it occured
def check_for_line():
    data = True #we will form loop so that it read every line till it find word
    line_no =1
    with open("practice.txt","r") as f:
     while data:
        data = f.readline()
        if("learning" in data):
            print(line_no)
            return
        line_no+=1


    return -1 #if not found
print(check_for_line()) 
 #if found then it will return from there only
