#a
#ab
#abc
#abcd
#abcde
n=int(input("n:"))
ch=97
for i in range(1,n+1):
    for j in range(i):
        print(chr(ch+j),end=" ")
        
    print()    
