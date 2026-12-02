# given the names and grades of N students.store them in a nested list and print the names of students having second lowest grade.
#if there are multiple students with second lowest grade order their names alphabetically and print each name on new line
n = int(input())
students = [] #this is done whenever you want to make a list in which each pair is also in closed bracket
for i in range(n):
    name = input()
    grades = float(input())
    students.append([name,grades])

lowest = min(s[1] for s in students)  #s[1] is because grades have index 1 in the particular pair list
second_lowest = min(s[1] for s in students if s[1]!=lowest)
names = [s[0] for s in students if s[1]==second_lowest] #s[0] because name has index 0
if (s[1]==second_lowest for s in students):
    names.sort()
for name in names:
    print(name)