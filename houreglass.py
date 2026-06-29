#n=int(input("n"))
#for i in range (n-1,0,-1):
 #   print(" "*(n-i-1),end=" ")
  #  print("*"*(2*i+1))
#for i in range (n):
 #   print(" "*(n-i-1),end=" ")
#  print("*"*(2*i+1))

n=int(input("n"))
for i in range (n,0,-1):
    print(" "*(n-i)+("*"*(2*i-1)))
for i in range (0,n+1):
    print(" "*(n-i)+("*"*(2*i-1)))    