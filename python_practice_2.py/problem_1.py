#Alice Bob and Carol have agreed to pool their Halloween cand and split it evenly among themselves.any candies left over will be smashed
#For example if they bring 91 candies they will take 30 each and smash 1
#Write an arithmetic expression below to calculate how man candies they must smash

alice_candies = 121
bob_candies = 77
carol_candies =109

to_smash = (alice_candies+bob_candies+carol_candies)%3
print(to_smash)