f = open("demo.txt", "r")
f.readline()#skip 1st line, necessary to do this
f.readline()#skip 2nd
line3= f.readline()#only want to read 3rd line 
print(line3)
f.close()
#file is in python so no need to copy file path but if any other place then copy entire file path
