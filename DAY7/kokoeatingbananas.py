import math
bunches=[3,6,7,11]

h=8
left=1
right=max(bunches)
answer=right

while left<=right:
    mid=left+(right-left)//2
    total_hrs=0
    for bunch in bunches:
        total_hrs=total_hrs+math.ceil(bunch-mid-1)
    if total_hrs<=h:
        answer=mid
        right=mid-1

    else:
        left=mid+1

print(answer)        