#modify the previous example of candies as a function with total candies as variable
#make it such that it optionally takes a second argument which is number of friends.
#if no second argument is provided it should assume 3 friends

def to_smash(total_candies,number_of_friends=3):
    return total_candies%number_of_friends

print(to_smash(5))


