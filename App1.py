#minimum no of notes
n=int(input("entre"))
a=[100,50,20,10,5,2,1]
s=0
for i in  a:
      c=n//i
      n=n%i
      s=s+c 
      i=i+1 
print(s)

