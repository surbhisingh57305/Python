#your function should meet the criteria:
#do not include documents where the keyword string shows up only as a part of a larger word. for example if she wants "closed" you would not include the string "enclosed".
#do not distinguish between upper case and lower case
#do not let commas or stops affect what is matched. "It is closed." would be included if the keyword is "closed"

def word_search(doc_list,keyword): #doc_list ek list jiske andar list elements honge and you have to find the index of list which contains the keyword
    indices = []
    for i,doc in enumerate(doc_list):  #i will tell the index of list and doc the components of that list
        tokens = doc.split()
        normalized = [token.rstrip('.,').lower() for token in tokens] #this will remove all punctuation marks and convert uppercase to lower
        if keyword in normalized:
            indices.append(i)
    return indices