def bestTime(prices):
    mi=prices[0]
    ma=0
    for i in range(1,len(prices)):
        cur=prices[i]
        p=cur-mi
        ma=max(ma,p)
        mi=min(mi,cur)
    return ma
print(bestTime([5,9,8,7]))