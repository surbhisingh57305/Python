f = open("demo.txt", "w+")
f.write("hi")
print(f.read())#pointer hi ke aage h isliye kuch read nhi hoga
f.close
#is baar truncate hojaega