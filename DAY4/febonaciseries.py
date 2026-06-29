n=int(input("no:"))
num1=1
num2=2
sum=0
print(num1,\n,num2)

for i in range(0,n-2):
    sum=num1+num2
    num1=num2
    num2=sum
    print(sum)
    
