f = open("practice.txt", "r")
data = f.read()
new_data = data.replace("Java", "Python")
print(new_data)
f.close()
#dont't give space after\n as it will create space in anoher line