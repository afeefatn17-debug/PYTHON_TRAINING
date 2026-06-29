numbers=list(map(int,input("entre the list").split()))
k=int(input("threshold k:"))
freq=dict()


for num in numbers:
    freq[num]=freq.get(num,0)+1
for num,count in freq.items():   #items in bult funtin hear used for the distinary key and value
    if count>k:
        print(f"{num}:{count} times")