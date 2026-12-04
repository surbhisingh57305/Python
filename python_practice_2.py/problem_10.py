# given a list of meals served over some period of time
# if the same meal has been served two days in a row return True else False

def menu_is_boring(meals):
    for i in range(len(meals)-1):
        if (meals[i]==meals[i+1]):
            return True
    return False #this is indented here beacuse we do not want to return false everytime if no meal is served two times in a row then only return false