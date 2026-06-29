#num=list(map(int,input("entre=").split()))
num=list()
odd=0
even=0
for i in num:
    if i%2==0:
        even=even+1
    else:
        odd=odd+1    
print("odd=",odd,"even=",even)        