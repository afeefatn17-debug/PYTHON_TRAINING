weights = [1,2,3,4,5,6,7,8,9,10]
days = 5

left = max(weights)
right = sum(weights)
answer = right

while left <= right:
    mid = left + (right - left) // 2

    required_days = 1
    current_weight = 0

    for weight in weights:
        if current_weight + weight <= mid:
            current_weight += weight
        else:
            required_days += 1
            current_weight = weight

    if required_days <= days:
        answer = mid
        right = mid - 1
    else:
        left = mid + 1

print(answer)






#def shippingcapacity(weights,d):
#    left=max(weights)
#    right=sum(weights)
#    answer=right

#    while left<=right:
#        mid=left+(right-left)//2
#        total_d=1
#        current_load=0
#        for weight in weights:
#            if current_load+weight>mid:
#               total_d=total_d+1
#               current_load=0
#            current_load+=weight
#        if total_d<=d:
#           answer=mid
#           right=mid-1

#        else:
    
#           left=mid+1
    
#weights=[1,2,3,4,5,6,7,8,9,10]
#d=5
#print(shippingcapacity(weights,d))



