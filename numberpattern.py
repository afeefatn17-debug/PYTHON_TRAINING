

n=int(input("n"))
num=1
for i in range(0,n+1):
    for j in range(0,n+1):
       if(i>=j):
          print(num,end=" ")
          num=num+1
          
    print()          


n=int(input("n"))
num=1
for i in range(0,n+1):
    for j in range(i):
       print(num,end=" ")
       num=num+1            
    print()   