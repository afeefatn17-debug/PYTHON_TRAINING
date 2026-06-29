#numbers=list(map(int,input("entre=").split()))
#freq=dict()


#for num in numbers:
 #   freq[num]=freq.get(num,0)+1

#freq=dict()

#for num,valuve in freq.items():
#    if valuve==1:
#        freq.add(num)
#print(freq)


#product=input("entre id:").split()
#all_ids=set(product)
#duplicate=set()
#find duplicate
#for id in product:
#    if product.cunt(id)>1:
#        duplicate.add(id)
#
#lost_id=all_ids-duplicate
#print("lost product id:",lost_id)        


s = ["101", "102", "103", "104", "102", "105", "106", "103"]
#s=input("enter:").split()
#s = ["abc", "def", "abc", "xyz"]
d={}
result=set()
for i in s:
    d[i]=d.get(i, 0) + 1

for key in d:
    if d[key]==1:
        result.add(key)
print(result)
