t=int(input("T"))
p=int(input("P"))
c=int(input("C"))
tp=t*p
if t>=15 and c==1:
    ps=tp-(25*tp)//100
elif t<15 and c==1:
    ps=tp-(5*tp)//100
elif t>=15 and c==0:
      ps=tp-(20*tp)//100  
elif t<15 and c==0:
      ps=tp
      print("no discount")
else:
     print("invalid")      
print("ps=",ps,"catogry=",c)      
