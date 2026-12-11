f = open("practice.txt","r")
data = f.read()
print(data)
#to count even numbers
#first we have to cast individual number as integer value
#second method (best)
count = 0
nums = data.split(",")# comma ke baad split hojaenge
for val in nums:
    if(int(val)%2==0):
        count+=1
print(count)