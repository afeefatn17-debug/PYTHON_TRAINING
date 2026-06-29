N=eval(input("enter"))
sortby=input("enter sort")
def price(item):
    return item[1]
def key_alphabet(item):
    return item[0]
if sortby=="price":
    N1=sorted(N,key=price)
elif sortby=="key_alphabet":
    N1=sorted(N,key=key_alphabet)
print(N1)
