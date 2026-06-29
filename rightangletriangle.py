n=int(input("n"))

for i in range(0,n+1):

         print("*"*i)

     # decreas    
for i in range(n,0,-1):

         print("*"*i)


n=int(input("enter the no of rows"))
m=int(input("enter the no of columns"))
for i in range(n,0,-1):
    for j in range(1,m+1):
        if(i>=j):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()