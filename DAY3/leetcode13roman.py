ronum=input("entre the roman valve")
romanDict={
    'I':1,
    'V':5,
    'X':10,
    'L':50,
    'C':100,
    'D':500,
    'M':1000
}
total=0
for i in range(len(ronum)-1):
    if romanDict[ronum[i]]<romanDict[ronum[i+1]]:
        total=total-romanDict[ronum[i]]
    else:
        total=total+romanDict[ronum[i]]    

total=total+romanDict[ronum[-1]]
print(total)