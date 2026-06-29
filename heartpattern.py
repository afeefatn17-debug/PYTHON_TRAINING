n=int(input("n:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        if((i==1 and (j==1 or j==n)) or (i==1 and (j==2 or j==n-1)) or (i==2 and (j==3 or j==n-2)) or (i==n and (j==n+1 or j==0))):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()           
             
