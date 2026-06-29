n=int(input("e"))
c1=n//100
n=n%100

c2=n//50
n=n%50

c3=n//20
n=n%20

c4=n//10
n=n%10

c5=n//5
n=n%5

c6=n//2
n=n%2

c7=n//1
n=n%1

print(c1+c2+c3+c4+c5+c6+c7)