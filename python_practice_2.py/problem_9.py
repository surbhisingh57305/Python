# a list will be given with elements as numbers
#a number thresh will be given
# return a list with same length as l, where the element is true if l[i] is greater than thresh otherwise false

def elementwise_greater_than(L,thresh):
    result = []
    for i in range(len(L)-1):
        if(L[i]>thresh):
            result.append(True)
        else:
            result.append(False)
    return result