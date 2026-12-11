f = open("demo.txt", "r")
data = f.read()
print(data)
f.readline()#skip 1st line, necessary to do this
line2 = f.readline()
print(line2)
line3= f.readline()#only want to read 3rd line 
print(line3)
f.close()
#space will be created after reading both lines not in between because we have already read the data
#it will read the entire data first