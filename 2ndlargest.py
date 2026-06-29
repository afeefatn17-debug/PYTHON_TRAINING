 
a=int(input("a"))
b=int(input("b"))
c=int(input("c"))
if a>=b and a<=c or a>=c and a<=b :
    print("a is greater")
elif b>=a and b<=c or b<=a and b>=c:
     print("b is greater")    
else:
     print("c is greater")   