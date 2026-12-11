marks1 = int(input("enter 1st subject marks:"))
marks2 = int(input("enter 2nd subject marks:"))
marks3 = int(input("enter 3rd subject marks:"))
marks  = {}
marks.update({"phy" : marks1,})
marks.update({"chem" : marks2,})
marks.update({"math" : marks3,})
print(marks)
