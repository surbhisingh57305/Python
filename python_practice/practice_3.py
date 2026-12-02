#consider a list. the first line contains a integer n denoting the number of commands
# each line i of n subsequent lines contains one of the commands described in ques

n = int(input())
integer = []

for i in range(n):
    command, *line = input().split()
    integers = list(map(int,line))

if(command=="insert"):
    integer.insert(integers[0],integers[1])
if (command=="print"):
    print(integer)  #ise ek hi baar likhenge jab pehli baar print karvana ho phir jab dubara read krega to print krdega aage ke task
if (command=="remove"):
    integer.remove(integers[0])
if(command=="append"):
    integer.append(integers[0])
if (command=="sort"):
    integer.sort()
if(command=="pop"):
    integer.pop()
if (command=="reverse"):
    integer.reverse()