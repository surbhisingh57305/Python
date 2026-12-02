def split_and_join(line):
    line = line.split(" ")
    line = "-".join(line)
    return line

line = input()
result = split_and_join(line)
print(result)

#this method is used to first break the string and then join by-
#ex- string is hii guys
#first it will convert into "hii","guys"
#then hii-guys