numbers=list(map(int,input("entre the number:").split()))    #map is used for connect int to list
if len(numbers)==len(set(numbers)):
    print(False)
else:
    print(True)    

