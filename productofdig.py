n=int(input("n="))
prod=1
while (n!=0):
     ls=n%10
     n=n//10
     prod=prod*ls
print(prod)     