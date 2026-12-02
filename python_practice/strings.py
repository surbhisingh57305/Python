#you are given the firstname and lastname of a person on two different lines.Your task is to read them and print the following
# Hello firstname lastname! you just delved into python.
#The function accepts first and last name in form of string and is expected to return a string.

def print_full_name(first,last):
    print("Hello", first, last+"!", "You just delved into python.") #+ because naturally a space comes before exclamatory mark and we dont't want it

first = input()
last = input()
print_full_name(first,last)