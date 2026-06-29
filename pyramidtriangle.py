#    *     n-1
#   ***    n-2
#  *****   n-3  ie n-i
# *******
#*********


n=int(input("n"))
for i in range (0,n+1):
    print(" "*(n-i)+("*"*(2*i-1)))