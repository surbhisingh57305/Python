#finding a number in tuple
nums = (1,4,9,16,25,36,49,64,100,36)
x = 36
idx = 0
while idx<len(nums) :
    if(nums[idx] == x):
        print("found at index ", idx)
    else:
        print("finding")
    
    idx+=1