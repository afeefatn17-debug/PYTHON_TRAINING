n=int(input("n:"))

for i in range(0,n+1):
    print(("*"*i)+(" "*(n-i))+(" "*(n-i))+("*"*i))
         
for i in range(n,0,-1):

    print(("*"*i)+(" "*(n-i))+(" "*(n-i))+("*"*i))
        