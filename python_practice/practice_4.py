#given an integer n and n space-seperated integers as input,create a tuple ,t,of those n integers.Then compute and print result of hash(t)
# hash(t) turns an object into single integer fingerprint. The same input always give same number and different input diff numbers

n = int(input())
integer_list = map(int,input().split())
t = tuple(integer_list)
print(hash(t))