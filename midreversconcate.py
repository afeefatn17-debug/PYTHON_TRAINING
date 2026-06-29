n=input("name=")
l=len(n)//2
fp=n[:l]  # start to mid
sp=n[l:]  # mid to last
rvsfp=fp[::-1]  #[start stop decreement]
rvssp=sp[::-1]
result=rvsfp+rvssp
print(result)