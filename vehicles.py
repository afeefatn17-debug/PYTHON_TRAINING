w=int(input("w"))
v=int(input("v"))
n=v*2
w_4=(w-n)//2
w_2=v-w_4
if w%2!=0 or w_4<0 or w_2<0 :
    print("inv")
else:
    print("four",w_4,"two",w_2)    