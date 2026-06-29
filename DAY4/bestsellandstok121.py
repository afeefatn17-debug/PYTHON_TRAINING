#prices=[7,1,5,3,6,4]


#min_price = float('inf')
#max_profit = 0

#for price in prices:
#            min_price = min(min_price, price)
#            max_profit = max(max_profit, price - min_price)
#
#print(max_profit)




prices=list(map(int,input("entre the list").split()))   
minn=prices[0]
maxx=0
for i in range(1,len(prices)):
    if prices[i]<minn:
        minn=prices[i]
    else:
        profit=prices[i]-minn
    if profit>maxx:
        maxx=profit
print(maxx)
