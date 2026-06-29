nums={3,2,4,6}
target=6
see={}
for i in range(len(nums)):
    diff=target-nums[i]
            
    if diff in see:
       print(see[diff],i)
    see[nums[i]]=i
             