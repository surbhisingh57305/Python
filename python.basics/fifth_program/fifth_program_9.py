#for loop
string = "Surbhi_singh"
for character in string:
    if(character=="b"):
        print("b found")
        break
    print (character)
else:#if you want to print anything after completing a loop in for loop in case of break it will not be executed but if you simply write print("end") it will be executed in every case
    print("end")