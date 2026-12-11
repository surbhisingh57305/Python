f = open("demo.txt", "r")
data = f.read()
print(data)
print(type(data))
f.close()
#file is in python so no need to copy file path but if any other place then copy entire file path
