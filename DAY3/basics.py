#set={None,0,1,False}
#print(set)  # false is eliminated because 0 and false are same duplicate is delete
#set2={None,0,1}
#print(set2)

tuple_list=eval(input("entre the list of tuples: ")) # eval used we can give input as any way
k=int(input("column intex k:"))

product=1

for tup in tuple_list:
    product=product*tup[k]
print(f"product of valve: {k}:{product}")