#first 100 units ---> 1.5/units 
#next 100 units 2.5
#above 200 units 4
#calculate bill

n=int(input("entre the units consumed"))
if 0<=n<=100:
    print(n*1.5)
elif 100<n<=200:
    print((100*1.5)+((n-100)*2.5))
else:
    print((100*1.5)+(100*2.5)+((n-200)*4))        
