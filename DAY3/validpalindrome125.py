checkpalindrome=input("entre")
cleaned=""
for ch in checkpalindrome:
    if ch.isalnum():    #add only alpha
        cleaned+=ch.lower()
if cleaned==cleaned[::-10]:
        print(True)
else:
        print(False)        