# the first line should contain the integr n (tne number of students' records).
# the next n lines contain the names and marks obtained by a student each value seperated by space.
# the final line contains query_name 
# print the average of the marks array for the student whose name is provided in query name with 2 places of decimal
 
n = int(input())
student_marks = {} #we want to keep curly brackets enclosing the entire list
for i in range(n):
    name, *line =input().split() #name will accept names and line will add remaining items like marks
    scores = list(map(float,line))  #it will convert each value of line in floating value
    student_marks[name]=scores
query_name = input()
marks = student_marks[query_name]
avg = sum(marks)/len(marks)
print(f"{avg:.2f}")

# in input write 
#in first line value of n
#in n line name marks1 marks2 marks3 ...
#in last line query name
