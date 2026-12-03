#We are using list to record people who attended party and what order they arrived in.
# A guest is considered fashionably late if they arrived after at least half the guests but is not the last guest.
#make a function which takes a list of attendees as well as a person and find who is fashionably late

def fashionably_late(arrivals,name): #arrivals is list and name are the elements
    if (arrivals.index(name)>(len(arrivals)-1)/2 and arrivals.index(name)!=len(arrivals)-1):
        return True
    else:
        return False

    #isme input mein hum ek list denge names ki aur ek name denge jiske liye hume check krna h
    